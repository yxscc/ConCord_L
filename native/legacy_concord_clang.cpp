#include <clang/AST/ASTConsumer.h>
#include <clang/AST/ASTContext.h>
#include <clang/AST/ExprCXX.h>
#include <clang/AST/RecursiveASTVisitor.h>
#include <clang/AST/ParentMapContext.h>
#include <clang/AST/RecordLayout.h>
#include <clang/Analysis/CFG.h>
#include <clang/Basic/Diagnostic.h>
#include <clang/Frontend/CompilerInstance.h>
#include <clang/Frontend/FrontendActions.h>
#include <clang/Index/USRGeneration.h>
#include <clang/Lex/Lexer.h>
#include <clang/Tooling/CompilationDatabase.h>
#include <clang/Tooling/Tooling.h>
#include <llvm/ADT/SmallString.h>
#include <llvm/Support/JSON.h>
#include <llvm/Support/FormatVariadic.h>
#include <llvm/Support/raw_ostream.h>
#include <fstream>
#include <algorithm>
#include <optional>
#include <map>
#include <set>
#include <string>
#include <vector>

using namespace clang;
using namespace clang::tooling;
namespace J = llvm::json;

static std::string sourceRoot, scope, outputFile;
static J::Array functions, diagnostics, globalInitializers, constantEnumInitializers, globalDeclarations;
static bool invalidCFG = false;
static std::set<std::string> ambiguousFunctionSymbols;

class Exporter : public RecursiveASTVisitor<Exporter> {
  ASTContext &ctx;
  SourceManager &sm;
  std::map<const CXXConstructExpr *, const VarDecl *> owners;
  std::map<const CXXConstructExpr *, const CXXNewExpr *> allocations;
  std::map<const CXXConstructExpr *, const FieldDecl *> members;
  std::set<const CXXConstructExpr *> bases;
  std::map<const CallExpr *, unsigned> callIds;
  std::map<std::string, const FunctionDecl *> exportedFunctions;
  const FunctionDecl *currentFunction = nullptr;
  std::set<std::string> captureDiagnostics;

  std::string file(SourceLocation loc) const {
    std::string path = sm.getFilename(sm.getExpansionLoc(loc)).str();
    // Resolve exported/symlinked headers to their actual source identity.
    if (loc.isValid())
      if (const auto *entry = sm.getFileEntryForID(sm.getFileID(sm.getExpansionLoc(loc))))
        if (!entry->tryGetRealPathName().empty()) path = entry->tryGetRealPathName().str();
    if (path.compare(0, sourceRoot.size(), sourceRoot) == 0 &&
        (path.size() == sourceRoot.size() || path[sourceRoot.size()] == '/')) {
      path.erase(0, sourceRoot.size());
      if (!path.empty() && path[0] == '/') path.erase(0, 1);
    }
    return path;
  }
  J::Object location(SourceLocation loc) const {
    loc = sm.getExpansionLoc(loc);
    if (loc.isInvalid()) return J::Object{{"file", ""}, {"line", 0}, {"offset", -1}};
    return J::Object{{"file", file(loc)}, {"line", (int64_t)sm.getExpansionLineNumber(loc)},
                     {"offset", (int64_t)sm.getFileOffset(loc)}};
  }
  std::string text(const Stmt *s) const {
    if (!s) return "";
    bool bad = false;
    auto value = Lexer::getSourceText(CharSourceRange::getTokenRange(s->getSourceRange()),
                                     sm, ctx.getLangOpts(), &bad);
    return bad ? s->getStmtClassName() : value.str();
  }
  std::string canonicalSymbol(const Decl *d) const {
    if (!d) return "";
    llvm::SmallString<256> usr;
    std::string result;
    if (!index::generateUSRForDecl(d->getCanonicalDecl(), usr)) result = usr.str().str();
    else result = file(d->getLocation()) + ":" + std::to_string(sm.getFileOffset(sm.getExpansionLoc(d->getLocation())));
    // Instantiated function templates can give distinct local lambdas the
    // same Clang USR. Preserve both closures and all their members/parameters.
    const CXXRecordDecl *closure = dyn_cast<CXXRecordDecl>(d);
    if (!closure || !closure->isLambda()) {
      closure = nullptr;
      for (const DeclContext *dc = d->getDeclContext(); dc && !dc->isTranslationUnit(); dc = dc->getParent()) {
        if (const auto *record = dyn_cast<CXXRecordDecl>(dc)) {
          if (record->isLambda()) { closure = record; break; }
        }
      }
    }
    if (closure) {
      SourceLocation loc = sm.getExpansionLoc(closure->getLocation());
      result += "@closure:" + file(loc) + ":" + std::to_string(sm.getFileOffset(loc));
    }
    return result;
  }
  // Internal-linkage entities belong to one translation unit even when
  // their declaration comes from a shared header. Never merge their bodies
  // or storage with another TU solely because Clang's USR is identical.
  bool unitLocal(const Decl *decl) const {
    if (!decl) return false;
    if (const auto *named = dyn_cast<NamedDecl>(decl)) {
      Linkage linkage = named->getLinkageInternal();
      if (linkage == Linkage::Internal || linkage == Linkage::UniqueExternal) return true;
      if (linkage != Linkage::None) return false;
    }
    for (const DeclContext *dc = decl->getDeclContext(); dc && !dc->isTranslationUnit(); dc = dc->getParent()) {
      if (const auto *named = dyn_cast<NamedDecl>(dc)) {
        Linkage linkage = named->getLinkageInternal();
        if (linkage == Linkage::Internal || linkage == Linkage::UniqueExternal) return true;
      }
    }
    return false;
  }
  std::string translationUnit() const {
    return file(sm.getLocForStartOfFile(sm.getMainFileID()));
  }
  std::string symbol(const Decl *decl) const {
    std::string result = canonicalSymbol(decl);
    if (unitLocal(decl)) result += "@translation-unit:" + translationUnit();
    return result;
  }
  bool wanted(SourceLocation loc) const {
    auto path = file(loc);
    size_t start = 0;
    while (start <= scope.size()) {
      size_t end = scope.find(',', start);
      auto prefix = scope.substr(start, end == std::string::npos ? end : end - start);
      if (!prefix.empty() && path.compare(0, prefix.size(), prefix) == 0) return true;
      if (end == std::string::npos) break;
      start = end + 1;
    }
    return false;
  }
  // Clang embeds absolute source paths in anonymous/lambda type names.
  // Canonicalize compiler type metadata only; preserve literal/source text.
  std::string typeName(QualType type) const {
    std::string result = type.getAsString();
    const std::string prefix = sourceRoot + "/";
    size_t at = 0;
    while ((at = result.find(prefix, at)) != std::string::npos)
      result.erase(at, prefix.size());
    return result;
  }
  // Preserve structural enum initializer elements, without interpreting
  // arbitrary constructor calls or evaluating source text as an enum set.
  bool enumElements(const Expr *expr, J::Array &elements) {
    if (!expr) return false;
    expr = expr->IgnoreParenImpCasts();
    if (auto *x = dyn_cast<ExprWithCleanups>(expr)) return enumElements(x->getSubExpr(), elements);
    if (auto *x = dyn_cast<CXXBindTemporaryExpr>(expr)) return enumElements(x->getSubExpr(), elements);
    if (auto *x = dyn_cast<MaterializeTemporaryExpr>(expr)) return enumElements(x->getSubExpr(), elements);
    if (auto *x = dyn_cast<CXXStdInitializerListExpr>(expr)) return enumElements(x->getSubExpr(), elements);
    if (auto *x = dyn_cast<CXXConstructExpr>(expr)) {
      if (!x->getNumArgs()) return false;
      for (auto *arg : x->arguments()) if (!enumElements(arg, elements)) return false;
      return true;
    }
    if (auto *x = dyn_cast<InitListExpr>(expr)) {
      for (auto *arg : x->inits()) if (!enumElements(arg, elements)) return false;
      return true;
    }
    if (auto *x = dyn_cast<DeclRefExpr>(expr)) {
      if (auto *item = dyn_cast<EnumConstantDecl>(x->getDecl())) {
        elements.push_back(item->getQualifiedNameAsString()); return true;
      }
    }
    return false;
  }
  const FunctionDecl *declaringFunction(const Decl *decl) const {
    for (const DeclContext *dc = decl->getDeclContext(); dc; dc = dc->getParent())
      if (const auto *function = dyn_cast<FunctionDecl>(dc)) return function;
    return nullptr;
  }
  bool sameFunction(const FunctionDecl *left, const FunctionDecl *right) const {
    return left && right && left->getCanonicalDecl() == right->getCanonicalDecl();
  }
  J::Object unsupportedCapture(const Expr *expr, const ValueDecl *decl, const std::string &reason) {
    std::string identity = decl ? symbol(decl) : "captured-this";
    std::string current = currentFunction ? symbol(currentFunction) : "";
    const FunctionDecl *owner = decl ? declaringFunction(decl) : nullptr;
    if (captureDiagnostics.insert(current + ":" + identity).second) {
      J::Object diagnostic = location(expr->getExprLoc());
      diagnostic["severity"] = "warning";
      diagnostic["code"] = "unsupported_capture";
      diagnostic["function"] = current;
      diagnostic["declaration"] = identity;
      diagnostic["message"] = reason + "; closure-environment transfer is not implemented";
      diagnostics.push_back(std::move(diagnostic));
    }
    J::Object result{{"kind", "unsupported_capture"}, {"id", identity},
                     {"owner_function", owner ? symbol(owner) : ""},
                     {"current_function", current}, {"reason", reason},
                     {"type", typeName(expr->getType())}};
    if (decl) result["name"] = decl->getNameAsString();
    return result;
  }
  bool pointerLike(const Expr *expr) const {
    if (!expr) return false;
    if (expr->getType()->isPointerType() || expr->getType()->isReferenceType()) return true;
    // An lvalue-to-rvalue conversion reads a scalar; it no longer denotes
    // the identity of the declaration's referred object.
    if (expr->isPRValue()) return false;
    const Expr *core = expr->IgnoreParenImpCasts();
    // Expressions of reference type have been adjusted to their referred type.
    if (auto *ref = dyn_cast<DeclRefExpr>(core))
      return ref->getDecl()->getType()->isPointerType() || ref->getDecl()->getType()->isReferenceType();
    if (auto *member = dyn_cast<MemberExpr>(core))
      return member->getMemberDecl()->getType()->isPointerType() || member->getMemberDecl()->getType()->isReferenceType();
    if (auto *call = dyn_cast<CallExpr>(core))
      if (const auto *function = call->getDirectCallee())
        return function->getReturnType()->isPointerType() || function->getReturnType()->isReferenceType();
    return false;
  }
  J::Value value(const Expr *expr) {
    J::Value result = valueImpl(expr);
    if (expr) if (auto *object = result.getAsObject()) {
      if (const auto *member = dyn_cast<MemberExpr>(expr->IgnoreParenImpCasts()))
        (*object)["canonical_id"] = canonicalSymbol(member->getMemberDecl());
      (*object)["pointer_like"] = pointerLike(expr);
      (*object)["scalar_value"] = !pointerLike(expr) &&
        (expr->getType()->isArithmeticType() || expr->getType()->isEnumeralType());
      // Macro source ranges can be unavailable (e.g. NULL becomes the text
      // "IntegerLiteral"). Preserve compiler facts, never parse the spelling.
      // Evaluate the original expression, including its implicit conversions.
      if (auto kind = object->getString("kind"); kind && *kind == "literal") {
        Expr::EvalResult constant;
        if (expr->EvaluateAsInt(constant, ctx)) {
          llvm::SmallString<32> number;
          constant.Val.getInt().toString(number, 10);
          (*object)["constant_integer"] = number.str().str();
        }
        if ((expr->getType()->isPointerType() || expr->getType()->isNullPtrType()) &&
            expr->isNullPointerConstant(ctx, Expr::NPC_ValueDependentIsNotNull) != Expr::NPCK_NotNull)
          (*object)["constant_null"] = true;
      }
    }
    return result;
  }
  J::Value valueImpl(const Expr *expr) {
    if (!expr) return J::Object{{"kind", "none"}};
    if (auto *argument = dyn_cast<CXXDefaultArgExpr>(expr)) return value(argument->getExpr());
    if (auto *initializer = dyn_cast<CXXDefaultInitExpr>(expr)) return value(initializer->getExpr());
    expr = expr->IgnoreParens();
    if (const auto *cast = dyn_cast<CastExpr>(expr)) {
      CastKind kind = cast->getCastKind();
      if (kind == CK_Dynamic)
        return J::Object{{"kind", "unknown"}, {"text", "runtime-dependent class pointer adjustment"}, {"type", typeName(expr->getType())}};
      if (kind == CK_DerivedToBase || kind == CK_UncheckedDerivedToBase || kind == CK_BaseToDerived) {
        QualType derivedType = kind == CK_BaseToDerived ? cast->getType() : cast->getSubExpr()->getType();
        if (derivedType->isPointerType() || derivedType->isReferenceType()) derivedType = derivedType->getPointeeType();
        const CXXRecordDecl *record = derivedType->getAsCXXRecordDecl();
        int64_t offset = 0;
        bool known = record && record->isCompleteDefinition() && !record->isDependentContext() && !cast->path_empty();
        for (const auto *base : cast->path()) {
          if (!known || base->isVirtual()) { known = false; break; }
          const CXXRecordDecl *next = base->getType()->getAsCXXRecordDecl();
          if (!next || !next->isCompleteDefinition()) { known = false; break; }
          offset += ctx.getASTRecordLayout(record).getBaseClassOffset(next).getQuantity() * ctx.getCharWidth();
          record = next;
        }
        if (!known)
          return J::Object{{"kind", "unknown"}, {"text", "virtual or incomplete class pointer adjustment"}, {"type", typeName(expr->getType())}};
        if (kind == CK_BaseToDerived) offset = -offset;
        if (!offset) return value(cast->getSubExpr());
        return J::Object{{"kind", "static_subobject"}, {"base", value(cast->getSubExpr())},
                         {"offset_bits", offset}, {"type", typeName(expr->getType())}};
      }
      return value(cast->getSubExpr());
    }
    if (const auto *constant = dyn_cast<ConstantExpr>(expr)) return value(constant->getSubExpr());
    // Recognize the structural container_of idiom after macro expansion:
    // ((record *)((char *)member_pointer - offsetof(record, member))).
    if (auto *statementExpr = dyn_cast<StmtExpr>(expr)) {
      if (!statementExpr->getSubStmt()->body_empty()) {
        if (auto *last = dyn_cast<Expr>(statementExpr->getSubStmt()->body_back())) {
          const Expr *core = last;
          while (auto *cast = dyn_cast<CastExpr>(core->IgnoreParens())) core = cast->getSubExpr();
          if (auto *binary = dyn_cast<BinaryOperator>(core->IgnoreParenImpCasts())) {
            if (binary->getOpcode() == BO_Sub) {
              if (auto *offset = dyn_cast<OffsetOfExpr>(binary->getRHS()->IgnoreParenImpCasts())) {
                bool fieldsOnly = offset->getNumComponents() > 0;
                for (unsigned i = 0; i < offset->getNumComponents(); ++i)
                  fieldsOnly &= offset->getComponent(i).getKind() == OffsetOfNode::Field;
                if (fieldsOnly) {
                  // offsetof(Outer, embedded.member) is an ordered field path.
                  // Invert each compiler-resolved field, from inner to outer;
                  // do not guess an owner for array or unknown offsets.
                  J::Value owner = value(binary->getLHS());
                  for (unsigned i = offset->getNumComponents(); i > 0; --i) {
                    auto *field = offset->getComponent(i - 1).getField();
                    owner = J::Object{{"kind", "container"}, {"base", std::move(owner)},
                      {"member", symbol(field)}, {"name", field->getNameAsString()},
                      {"type", typeName(expr->getType())}};
                  }
                  return owner;
                }
              }
            }
          }
        }
      }
    }
    if (auto *lambda = dyn_cast<LambdaExpr>(expr)) {
      J::Array captures;
      auto initializer = lambda->capture_init_begin();
      for (const auto &capture : lambda->captures()) {
        J::Object item{{"is_this", capture.capturesThis()},
                       {"by_reference", capture.getCaptureKind() == LCK_ByRef},
                       {"value", value(*initializer++)}};
        if (capture.capturesVariable()) {
          item["decl"] = symbol(capture.getCapturedVar());
          item["name"] = capture.getCapturedVar()->getNameAsString();
          if (const auto *owner = declaringFunction(capture.getCapturedVar())) item["owner_function"] = symbol(owner);
        }
        captures.push_back(std::move(item));
      }
      return J::Object{{"kind", "lambda"}, {"function", symbol(lambda->getCallOperator())},
                       {"key", temporaryKey(lambda)}, {"captures", std::move(captures)},
                       {"closure_environment_supported", false}, {"type", typeName(lambda->getType())}};
    }
    if (auto *d = dyn_cast<DeclRefExpr>(expr)) {
      const ValueDecl *decl = d->getDecl();
      if (auto *constant = dyn_cast<EnumConstantDecl>(decl))
        return J::Object{{"kind", "enum_constant"}, {"id", symbol(constant)},
                         {"name", constant->getQualifiedNameAsString()},
                         {"value", (int64_t)constant->getInitVal().getSExtValue()}};
      J::Object result{{"kind", isa<FunctionDecl>(decl) ? "function" : "decl"},
                       {"id", symbol(decl)}, {"name", decl->getNameAsString()}, {"type", typeName(expr->getType())}};
      if (const auto *var = dyn_cast<VarDecl>(decl)) {
        const FunctionDecl *owner = declaringFunction(var);
        if (currentFunction && owner && (isa<ParmVarDecl>(var) || var->hasLocalStorage()) && !sameFunction(owner, currentFunction))
          return unsupportedCapture(expr, var, "reference to a variable declared in another function");
      }
      if (auto *p = dyn_cast<ParmVarDecl>(decl)) {
        result["owner_function"] = symbol(declaringFunction(p));
        result["kind"] = "param"; result["index"] = (int64_t)p->getFunctionScopeIndex();
      }
      return result;
    }
    if (auto *self = dyn_cast<CXXThisExpr>(expr)) {
      if (auto *method = dyn_cast_or_null<CXXMethodDecl>(currentFunction))
        if (method->getParent()->isLambda()) {
          const auto *record = self->getType()->getPointeeType()->getAsCXXRecordDecl();
          if (record && record->getCanonicalDecl() != method->getParent()->getCanonicalDecl())
            return unsupportedCapture(expr, nullptr, "reference to captured enclosing this");
        }
      return J::Object{{"kind", "this"}, {"type", typeName(expr->getType())}};
    }
    if (auto *m = dyn_cast<MemberExpr>(expr)) {
      J::Object result{{"kind", "field"}, {"id", symbol(m->getMemberDecl())},
                       {"name", m->getMemberDecl()->getNameAsString()}, {"qualified_name", m->getMemberDecl()->getQualifiedNameAsString()}, {"base", value(m->getBase())},
                       {"type", typeName(expr->getType())}, {"canonical_type", typeName(expr->getType().getCanonicalType())}};
      if (auto *field = dyn_cast<FieldDecl>(m->getMemberDecl())) {
        const auto *record = field->getParent();
        QualType type = field->getType();
        if (!field->isBitField() && record->isCompleteDefinition() && !record->isDependentContext() &&
            !type->isDependentType() && !type->isIncompleteType() && !type->isVariablyModifiedType()) {
          result["storage_layout"] = J::Object{
              {"offset_bits", (int64_t)ctx.getFieldOffset(field)},
              {"size_bits", (int64_t)ctx.getTypeSize(type)},
              {"pointer_like", type->isPointerType() || type->isReferenceType()}};
        }
      }
      return result;
    }
    if (auto *u = dyn_cast<UnaryOperator>(expr)) {
      return J::Object{{"kind", u->getOpcode() == UO_AddrOf ? "address" : u->getOpcode() == UO_Deref ? "deref" : "unary"},
                       {"op", UnaryOperator::getOpcodeStr(u->getOpcode()).str()}, {"base", value(u->getSubExpr())}};
    }
    if (auto *c = dyn_cast<CastExpr>(expr)) return value(c->getSubExpr());
    if (auto *a = dyn_cast<ArraySubscriptExpr>(expr))
      return J::Object{{"kind", "index"}, {"base", value(a->getBase())}, {"index", value(a->getIdx())}};
    if (auto *c = dyn_cast<CallExpr>(expr)) {
      auto inserted = callIds.emplace(c, callIds.size());
      std::string key = file(c->getExprLoc()) + ":" + std::to_string(sm.getFileOffset(sm.getExpansionLoc(c->getExprLoc()))) +
        ":call:" + std::to_string(inserted.first->second) + ":" + (c->getDirectCallee() ? symbol(c->getDirectCallee()) : "indirect");
      return J::Object{{"kind", "call_result"}, {"key", key}, {"type", typeName(expr->getType())}};
    }
    if (auto *n = dyn_cast<CXXNewExpr>(expr))
      return J::Object{{"kind", "allocation"}, {"key", file(n->getExprLoc()) + ":" + std::to_string(sm.getFileOffset(sm.getExpansionLoc(n->getExprLoc())))},
                       {"type", typeName(n->getAllocatedType())}};
    if (auto *c = dyn_cast<CXXConstructExpr>(expr)) {
      J::Object result{{"kind", "constructed"}, {"type", typeName(c->getType())}};
      if (c->getConstructor()->isCopyOrMoveConstructor() && c->getNumArgs()) result["copy_source"] = value(c->getArg(0));
      return result;
    }
    if (auto *b = dyn_cast<ExprWithCleanups>(expr)) return value(b->getSubExpr());
    if (auto *b = dyn_cast<CXXBindTemporaryExpr>(expr)) return value(b->getSubExpr());
    if (auto *m = dyn_cast<MaterializeTemporaryExpr>(expr)) return value(m->getSubExpr());
    if (isa<IntegerLiteral>(expr) || isa<CXXBoolLiteralExpr>(expr) || isa<StringLiteral>(expr) || isa<CXXNullPtrLiteralExpr>(expr) || isa<GNUNullExpr>(expr))
      return J::Object{{"kind", "literal"}, {"text", text(expr)}};
    return J::Object{{"kind", "unknown"}, {"ast_kind", expr->getStmtClassName()}, {"text", text(expr)},
                     {"type", typeName(expr->getType())}};
  }
  J::Value conditionValue(const Expr *expr) {
    if (!expr) return J::Object{{"kind", "none"}};
    Expr::EvalResult constant;
    if (expr->EvaluateAsInt(constant, ctx)) {
      llvm::SmallString<32> number;
      constant.Val.getInt().toString(number, 10);
      return J::Object{{"kind", "literal"}, {"text", text(expr)},
                       {"constant_integer", number.str().str()}};
    }
    expr = expr->IgnoreParenImpCasts();
    if (auto *binary = dyn_cast<BinaryOperator>(expr))
      return J::Object{{"kind", "binary_condition"},
                       {"operator", BinaryOperator::getOpcodeStr(binary->getOpcode()).str()},
                       {"left", conditionValue(binary->getLHS())},
                       {"right", conditionValue(binary->getRHS())}};
    if (auto *unary = dyn_cast<UnaryOperator>(expr))
      return J::Object{{"kind", "unary_condition"},
                       {"operator", UnaryOperator::getOpcodeStr(unary->getOpcode()).str()},
                       {"operand", conditionValue(unary->getSubExpr())}};
    return value(expr);
  }
  J::Object callee(const FunctionDecl *function) {
    if (!function) return J::Object{{"callee", ""}, {"callee_name", "<indirect>"}};
    J::Object result{{"callee", symbol(function)}, {"callee_name", function->getQualifiedNameAsString()}};
    if (auto *method = dyn_cast<CXXMethodDecl>(function)) result["virtual_call"] = method->isVirtual();
    if (auto *constructor = dyn_cast<CXXConstructorDecl>(function)) {
      result["constructor_record"] = symbol(constructor->getParent());
      result["callee_trivial"] = constructor->isTrivial();
    }
    return result;
  }
  std::string temporaryKey(const Expr *expr) const {
    SourceLocation loc = sm.getExpansionLoc(expr->getExprLoc());
    return file(loc) + ":" + std::to_string(sm.getFileOffset(loc));
  }
  std::string accessMode(const Expr *expr) const {
    const Stmt *child = expr;
    for (int step = 0; step < 12; ++step) {
      auto parents = ctx.getParents(*child);
      if (parents.empty()) break;
      const Stmt *parent = parents[0].get<Stmt>();
      if (!parent) break;
      if (auto *cast = dyn_cast<ImplicitCastExpr>(parent)) {
        if (cast->getCastKind() == CK_LValueToRValue) return "read";
        child = parent; continue;
      }
      if (isa<ParenExpr>(parent)) { child = parent; continue; }
      if (auto *binary = dyn_cast<BinaryOperator>(parent))
        if (binary->isAssignmentOp() && binary->getLHS() == child) return "address";
      if (auto *unary = dyn_cast<UnaryOperator>(parent))
        if (unary->getOpcode() == UO_AddrOf || unary->isIncrementDecrementOp()) return "address";
      if (isa<MemberExpr>(parent)) return "address";
      break;
    }
    return "access";
  }
  J::Object statement(const Stmt *stmt) {
    J::Object row = location(stmt->getBeginLoc());
    row["code"] = text(stmt); row["ast_kind"] = stmt->getStmtClassName(); row["kind"] = "stmt";
    if (auto *call = dyn_cast<CallExpr>(stmt)) {
      row["kind"] = "call";
      for (auto &item : callee(call->getDirectCallee())) row[item.first] = std::move(item.second);
      J::Array args;
      unsigned firstArgument = 0;
      if (isa<CXXOperatorCallExpr>(call)) {
        if (auto *method = dyn_cast_or_null<CXXMethodDecl>(call->getDirectCallee()))
          if (!method->isStatic() && call->getNumArgs()) {
            row["receiver"] = value(call->getArg(0));
            firstArgument = 1;
          }
      }
      for (unsigned i = firstArgument; i < call->getNumArgs(); ++i)
        args.push_back(value(call->getArg(i)));
      row["args"] = std::move(args);
      if (auto *member = dyn_cast<CXXMemberCallExpr>(call)) row["receiver"] = value(member->getImplicitObjectArgument());
      if (auto *member = dyn_cast<CXXMemberCallExpr>(call))
        if (auto *calleeExpr = dyn_cast<MemberExpr>(member->getCallee()->IgnoreParenImpCasts()))
          if (calleeExpr->hasQualifier()) row["virtual_call"] = false;
      row["result"] = value(call);
      if (!call->getDirectCallee()) row["callee_expression"] = value(call->getCallee());
    } else if (auto *ctor = dyn_cast<CXXConstructExpr>(stmt)) {
      row["kind"] = "call"; row["implicit"] = "constructor";
      for (auto &item : callee(ctor->getConstructor())) row[item.first] = std::move(item.second);
      J::Array args;
      for (auto *arg : ctor->arguments()) args.push_back(value(arg));
      row["args"] = std::move(args);
      auto it = owners.find(ctor);
      if (it != owners.end()) row["receiver"] = J::Object{{"kind", "decl"}, {"id", symbol(it->second)}, {"name", it->second->getNameAsString()}};
      else if (allocations.count(ctor)) row["receiver"] = value(allocations.at(ctor));
      else if (members.count(ctor)) {
        const FieldDecl *field = members.at(ctor);
        row["receiver"] = J::Object{{"kind", "field"}, {"base", J::Object{{"kind", "this"}}}, {"id", symbol(field)}, {"name", field->getNameAsString()}};
      } else if (bases.count(ctor)) {
        row["receiver"] = J::Object{{"kind", "this"}}; row["implicit"] = "base_constructor";
      }
      else row["receiver"] = J::Object{{"kind", "temporary"}, {"key", temporaryKey(ctor)}};
    } else if (auto *binary = dyn_cast<BinaryOperator>(stmt)) {
      if (binary->isAssignmentOp()) {
        row["kind"] = "assign"; row["target"] = value(binary->getLHS()); row["value"] = value(binary->getRHS());
        row["resource"] = value(binary->getLHS()); row["mode"] = binary->isCompoundAssignmentOp() ? "readwrite" : "write";
      }
    } else if (auto *decl = dyn_cast<DeclStmt>(stmt)) {
      row["kind"] = "declare";
      J::Array bindings;
      for (auto *d : decl->decls()) if (auto *v = dyn_cast<VarDecl>(d)) {
        bindings.push_back(J::Object{{"target", J::Object{{"kind", "decl"}, {"id", symbol(v)}, {"name", v->getNameAsString()}, {"type", typeName(v->getType())}}},
                                    {"value", value(v->getInit())}});
      }
      row["bindings"] = std::move(bindings);
    } else if (auto *deletion = dyn_cast<CXXDeleteExpr>(stmt)) {
      row["kind"] = "release"; row["target"] = value(deletion->getArgument());
    } else if (auto *ret = dyn_cast<ReturnStmt>(stmt)) {
      row["kind"] = "return"; row["value"] = value(ret->getRetValue());
    } else if (auto *array = dyn_cast<ArraySubscriptExpr>(stmt)) {
      std::string mode = accessMode(array);
      row["kind"] = mode == "address" ? "stmt" : "access";
      row["resource"] = value(array); row["mode"] = mode;
    } else if (auto *member = dyn_cast<MemberExpr>(stmt)) {
      if (isa<FieldDecl>(member->getMemberDecl())) {
        std::string mode = accessMode(member);
        row["kind"] = mode == "address" ? "stmt" : "access";
        row["resource"] = value(member); row["mode"] = mode;
      }
    } else if (auto *ref = dyn_cast<DeclRefExpr>(stmt)) {
      if (isa<VarDecl>(ref->getDecl())) {
        std::string mode = accessMode(ref);
        row["kind"] = mode == "address" ? "stmt" : "access"; row["resource"] = value(ref); row["mode"] = mode;
      }
    } else if (auto *unary = dyn_cast<UnaryOperator>(stmt)) {
      if (unary->isIncrementDecrementOp()) {
        row["kind"] = "access"; row["resource"] = value(unary->getSubExpr()); row["mode"] = "readwrite";
      } else if (unary->getOpcode() == UO_Deref) {
        std::string mode = accessMode(unary);
        row["kind"] = mode == "read" ? "load" : "stmt";
        row["resource"] = value(unary); row["mode"] = mode;
      }
    }
    const Expr *memory = nullptr;
    if (const auto *unary = dyn_cast<UnaryOperator>(stmt)) {
      if (unary->getOpcode() == UO_Deref) memory = unary;
      else if (unary->isIncrementDecrementOp()) memory = unary->getSubExpr()->IgnoreParens();
    } else if (const auto *binary = dyn_cast<BinaryOperator>(stmt)) {
      if (binary->isAssignmentOp()) memory = binary->getLHS()->IgnoreParens();
    }
    if (const auto *deref = dyn_cast_or_null<UnaryOperator>(memory)) {
      QualType type = deref->getType();
      if (deref->getOpcode() == UO_Deref && !type->isDependentType() &&
          !type->isIncompleteType() && !type->isVariablyModifiedType())
        row["memory_access_width_bits"] = (int64_t)ctx.getTypeSize(type);
    }
    return row;
  }
public:
  explicit Exporter(ASTContext &context) : ctx(context), sm(context.getSourceManager()) {}
  bool shouldVisitTemplateInstantiations() const { return true; }
  bool shouldVisitImplicitCode() const { return true; }
  bool VisitVarDecl(VarDecl *var) {
    if (var->isFileVarDecl() && wanted(var->getLocation())) {
      J::Object row = location(var->getLocation());
      row["id"] = symbol(var); row["name"] = var->getQualifiedNameAsString();
      row["type"] = typeName(var->getType());
      row["storage"] = "file_scope";
      globalDeclarations.push_back(std::move(row));
    }
    if (var->isFileVarDecl() && var->getType().isConstQualified() && wanted(var->getLocation())) {
      J::Array elements;
      if (enumElements(var->getInit(), elements) && !elements.empty()) {
        J::Object row = location(var->getLocation());
        row["id"] = symbol(var); row["name"] = var->getQualifiedNameAsString();
        row["type"] = typeName(var->getType()); row["elements"] = std::move(elements);
        constantEnumInitializers.push_back(std::move(row));
      }
    }
    if (var->getInit()) {
      const Expr *init = var->getInit()->IgnoreParenImpCasts();
      if (auto *cleanup = dyn_cast<ExprWithCleanups>(init)) init = cleanup->getSubExpr();
      if (auto *ctor = dyn_cast<CXXConstructExpr>(init)) owners[ctor] = var;
      if (var->isFileVarDecl() && wanted(var->getLocation())) {
        if (auto *ctor = dyn_cast<CXXConstructExpr>(init)) {
          J::Object row = location(var->getLocation());
          row["kind"] = "call"; row["implicit"] = "global_constructor"; row["id"] = symbol(var);
          for (auto &item : callee(ctor->getConstructor())) row[item.first] = std::move(item.second);
          row["receiver"] = J::Object{{"kind", "decl"}, {"id", symbol(var)}, {"name", var->getNameAsString()}};
          J::Array args; for (auto *arg : ctor->arguments()) args.push_back(value(arg));
          row["args"] = std::move(args); row["code"] = var->getNameAsString();
          if (const CXXRecordDecl *record = var->getType()->getAsCXXRecordDecl())
            if (const CXXDestructorDecl *destructor = record->getDestructor()) row["destructor"] = callee(destructor);
          globalInitializers.push_back(std::move(row));
        }
      }
    }
    return true;
  }
  bool VisitCXXNewExpr(CXXNewExpr *expr) {
    if (auto *ctor = expr->getConstructExpr()) allocations[ctor] = expr;
    return true;
  }
  bool VisitFunctionDecl(FunctionDecl *function) {
    if (!function->doesThisDeclarationHaveABody() || !wanted(function->getLocation()) || function->isDependentContext()) return true;
    auto inserted = exportedFunctions.emplace(symbol(function), function);
    if (!inserted.second) {
      if (sameFunction(inserted.first->second, function)) return true;
      invalidCFG = true;
      ambiguousFunctionSymbols.insert(symbol(function));
      diagnostics.push_back(J::Object{{"severity", "warning"}, {"code", "symbol_collision"}, {"message", "Distinct function declarations share an exported symbol; ambiguous bodies omitted"}, {"function", symbol(function)}});
      return true;
    }
    currentFunction = function;
    owners.clear(); allocations.clear(); members.clear(); bases.clear(); callIds.clear();
    if (auto *constructor = dyn_cast<CXXConstructorDecl>(function)) {
      for (auto *init : constructor->inits()) {
        if (auto *ctor = dyn_cast<CXXConstructExpr>(init->getInit()->IgnoreParenImpCasts())) {
          if (init->isMemberInitializer()) members[ctor] = init->getMember();
          else if (init->isBaseInitializer()) bases.insert(ctor);
        }
      }
    }
    // Constructor receiver declarations must be indexed before iterating CFG.
    class OwnerVisitor : public RecursiveASTVisitor<OwnerVisitor> {
      Exporter &owner;
    public:
      explicit OwnerVisitor(Exporter &value) : owner(value) {}
      bool VisitVarDecl(VarDecl *var) { return owner.VisitVarDecl(var); }
      bool VisitCXXNewExpr(CXXNewExpr *expr) { return owner.VisitCXXNewExpr(expr); }
      bool VisitCallExpr(CallExpr *expr) { owner.callIds.emplace(expr, owner.callIds.size()); return true; }
    } ownerVisitor(*this);
    if (auto *constructor = dyn_cast<CXXConstructorDecl>(function))
      for (auto *init : constructor->inits()) ownerVisitor.TraverseStmt(init->getInit());
    ownerVisitor.TraverseStmt(function->getBody());
    CFG::BuildOptions options;
    options.AddImplicitDtors = true;
    options.AddTemporaryDtors = true;
    options.AddInitializers = true;
    options.AddEHEdges = true;
    options.AddCXXNewAllocator = true;
    options.setAllAlwaysAdd();
    auto cfg = CFG::buildCFG(function, function->getBody(), &ctx, options);
    if (!cfg) {
      invalidCFG = true;
      diagnostics.push_back(J::Object{{"severity", "warning"}, {"code", "function_cfg_skipped"}, {"message", "CFG construction failed; this function omitted"}, {"function", function->getQualifiedNameAsString()}});
      currentFunction = nullptr;
      return true;
    }
    J::Object result = location(function->getLocation());
    result["canonical_id"] = canonicalSymbol(function);
    result["identity_scope"] = unitLocal(function) ? "translation_unit" : "program";
    if (unitLocal(function)) result["translation_unit"] = translationUnit();
    result["id"] = symbol(function); result["name"] = function->getQualifiedNameAsString();
    result["signature"] = typeName(function->getType());
    result["return_type"] = typeName(function->getReturnType());
    result["returns_reference"] = function->getReturnType()->isReferenceType();
    if (auto *method = dyn_cast<CXXMethodDecl>(function)) {
      result["record"] = symbol(method->getParent());
      result["static_method"] = method->isStatic();
      J::Array overrides;
      for (auto *overridden : method->overridden_methods()) overrides.push_back(symbol(overridden));
      result["overrides"] = std::move(overrides);
      J::Array ancestors;
      std::set<const CXXRecordDecl *> seen;
      std::vector<const CXXRecordDecl *> todo{method->getParent()};
      while (!todo.empty()) {
        const CXXRecordDecl *record = todo.back(); todo.pop_back();
        if (!seen.insert(record).second) continue;
        ancestors.push_back(symbol(record));
        if (const CXXRecordDecl *definition = record->getDefinition())
          for (auto &base : definition->bases())
            if (const CXXRecordDecl *parent = base.getType()->getAsCXXRecordDecl()) todo.push_back(parent);
      }
      result["record_lineage"] = std::move(ancestors);
    }
    result["entry"] = (int64_t)cfg->getEntry().getBlockID(); result["exit"] = (int64_t)cfg->getExit().getBlockID();
    J::Array params;
    for (auto *p : function->parameters()) params.push_back(J::Object{{"id", symbol(p)}, {"name", p->getNameAsString()}, {"type", typeName(p->getType())}, {"canonical_type", typeName(p->getType().getCanonicalType())}});
    result["parameters"] = std::move(params);
    J::Array blocks;
    for (const CFGBlock *block : *cfg) {
      J::Object b{{"id", (int64_t)block->getBlockID()}};
      J::Array events;
      int index = 0;
      for (const CFGElement &element : *block) {
        J::Object row;
        if (auto stmt = element.getAs<CFGStmt>()) row = statement(stmt->getStmt());
        else if (auto dtor = element.getAs<CFGAutomaticObjDtor>()) {
          row = location(dtor->getTriggerStmt()->getBeginLoc()); row["kind"] = "call"; row["implicit"] = "automatic_destructor";
          for (auto &item : callee(dtor->getDestructorDecl(ctx))) row[item.first] = std::move(item.second);
          row["args"] = J::Array{};
          row["receiver"] = J::Object{{"kind", "decl"}, {"id", symbol(dtor->getVarDecl())}, {"name", dtor->getVarDecl()->getNameAsString()}};
          row["code"] = "~" + dtor->getVarDecl()->getNameAsString();
        } else if (auto dtor = element.getAs<CFGDeleteDtor>()) {
          auto *expr = dtor->getDeleteExpr();
          row = location(expr->getExprLoc()); row["kind"] = "call"; row["implicit"] = "delete_destructor";
          for (auto &item : callee(dtor->getDestructorDecl(ctx))) row[item.first] = std::move(item.second);
          row["receiver"] = value(expr->getArgument()); row["args"] = J::Array{}; row["code"] = text(expr);
        } else if (auto dtor = element.getAs<CFGMemberDtor>()) {
          const FieldDecl *field = dtor->getFieldDecl();
          row = location(function->getLocation()); row["kind"] = "call"; row["implicit"] = "member_destructor";
          const CXXDestructorDecl *memberDtor = dtor->getDestructorDecl(ctx);
          if (!memberDtor)
            if (const auto *record = field->getType()->getAsCXXRecordDecl()) memberDtor = record->getDestructor();
          for (auto &item : callee(memberDtor)) row[item.first] = std::move(item.second);
          row["receiver"] = J::Object{{"kind", "field"}, {"base", J::Object{{"kind", "this"}}}, {"id", symbol(field)}, {"name", field->getNameAsString()}};
          row["args"] = J::Array{};
        } else if (auto dtor = element.getAs<CFGBaseDtor>()) {
          row = location(function->getLocation()); row["kind"] = "call"; row["implicit"] = "base_destructor";
          for (auto &item : callee(dtor->getBaseSpecifier()->getType()->getAsCXXRecordDecl()->getDestructor())) row[item.first] = std::move(item.second);
          row["receiver"] = J::Object{{"kind", "this"}}; row["args"] = J::Array{};
        } else if (auto dtor = element.getAs<CFGTemporaryDtor>()) {
          const Expr *expr = dtor->getBindTemporaryExpr()->getSubExpr();
          row = location(expr->getExprLoc()); row["kind"] = "call"; row["implicit"] = "temporary_destructor";
          for (auto &item : callee(dtor->getDestructorDecl(ctx))) row[item.first] = std::move(item.second);
          row["receiver"] = J::Object{{"kind", "temporary"}, {"key", temporaryKey(expr)}}; row["args"] = J::Array{};
        } else if (auto init = element.getAs<CFGInitializer>()) {
          const CXXCtorInitializer *i = init->getInitializer();
          row = location(i->getSourceLocation()); row["kind"] = "stmt";
          if (i->isMemberInitializer()) {
            row["kind"] = "assign";
            row["target"] = J::Object{{"kind", "field"}, {"name", i->getMember()->getNameAsString()},
                                      {"id", symbol(i->getMember())}, {"base", J::Object{{"kind", "this"}}}};
            row["value"] = value(i->getInit());
          }
        } else {
          row["kind"] = "cfg_aux"; row["element_kind"] = (int64_t)element.getKind();
        }
        if (auto implicit = row.getString("implicit")) {
          if (*implicit == "automatic_destructor" || *implicit == "member_destructor" ||
              *implicit == "base_destructor" || *implicit == "temporary_destructor") row["virtual_call"] = false;
        }
        row["id"] = symbol(function) + ":b" + std::to_string(block->getBlockID()) + ":e" + std::to_string(index++);
        events.push_back(std::move(row));
      }
      if (const Stmt *term = block->getTerminatorStmt()) {
        J::Object row = location(term->getBeginLoc()); row["kind"] = "branch"; row["ast_kind"] = term->getStmtClassName();
        if (const auto *condition = dyn_cast_or_null<Expr>(block->getTerminatorCondition())) {
          row["condition_code"] = text(condition);
        }
        // Clang CFG successor position 0 is true, position 1 false. Keep
        // unreachable positions as null instead of renumbering them.
        J::Array targets;
        for (auto successor : block->succs()) {
          if (const CFGBlock *next = successor.getReachableBlock()) targets.push_back((int64_t)next->getBlockID());
          else targets.push_back(nullptr);
        }
        row["branch_targets"] = std::move(targets);
        if (isa<SwitchStmt>(term)) {
          J::Array cases;
          for (auto successor : block->succs()) if (const CFGBlock *next = successor.getReachableBlock()) {
            const Stmt *label = next->getLabel();
            J::Object item{{"successor", (int64_t)next->getBlockID()}};
            if (const auto *branch = dyn_cast_or_null<CaseStmt>(label)) {
              item["value"] = value(branch->getLHS()); item["default"] = false;
            } else if (isa_and_nonnull<DefaultStmt>(label)) item["default"] = true;
            else continue;
            cases.push_back(std::move(item));
          }
          row["switch_cases"] = std::move(cases);
        }
        if (const auto *condition = dyn_cast_or_null<Expr>(block->getTerminatorCondition()))
          row["condition"] = conditionValue(condition);
        // Clang's two-way conditional CFG successors are ordered true, false.
        // Keep the actual successor IDs so a query can check edge domination.
        if ((isa<IfStmt>(term) || isa<WhileStmt>(term) || isa<ForStmt>(term)) && block->succ_size() == 2) {
          auto successor = block->succ_begin();
          if (const CFGBlock *yes = successor->getReachableBlock()) row["true_successor"] = (int64_t)yes->getBlockID();
          ++successor;
          if (const CFGBlock *no = successor->getReachableBlock()) row["false_successor"] = (int64_t)no->getBlockID();
        }

        if (auto implicit = row.getString("implicit")) {
          if (*implicit == "automatic_destructor" || *implicit == "member_destructor" ||
              *implicit == "base_destructor" || *implicit == "temporary_destructor") row["virtual_call"] = false;
        }
        row["id"] = symbol(function) + ":b" + std::to_string(block->getBlockID()) + ":term";
        events.push_back(std::move(row));
      }
      J::Array successors;
      for (auto successor : block->succs()) if (const CFGBlock *next = successor.getReachableBlock()) successors.push_back((int64_t)next->getBlockID());
      b["events"] = std::move(events); b["successors"] = std::move(successors); blocks.push_back(std::move(b));
    }
    result["blocks"] = std::move(blocks); functions.push_back(std::move(result));
    currentFunction = nullptr;
    return true;
  }
};

class Consumer : public ASTConsumer {
public:
  void HandleTranslationUnit(ASTContext &ctx) override {
    if (ctx.getDiagnostics().hasErrorOccurred()) return;
    Exporter exporter(ctx); exporter.TraverseDecl(ctx.getTranslationUnitDecl());
  }
};
class Action : public ASTFrontendAction {
  std::unique_ptr<ASTConsumer> CreateASTConsumer(CompilerInstance &, llvm::StringRef) override { return std::make_unique<Consumer>(); }
};
class CaptureDiagnostics : public DiagnosticConsumer {
public:
  void HandleDiagnostic(DiagnosticsEngine::Level level, const Diagnostic &info) override {
    DiagnosticConsumer::HandleDiagnostic(level, info);
    llvm::SmallString<512> message; info.FormatDiagnostic(message);
    J::Object d{{"severity", level >= DiagnosticsEngine::Error ? "error" : "warning"}, {"message", message.str().str()}};
    if (info.hasSourceManager() && info.getLocation().isValid()) {
      PresumedLoc loc = info.getSourceManager().getPresumedLoc(info.getLocation());
      if (loc.isValid()) { d["file"] = loc.getFilename(); d["line"] = (int64_t)loc.getLine(); }
    }
    diagnostics.push_back(std::move(d));
  }
};

int main(int argc, const char **argv) {
  if (argc < 5) { llvm::errs() << "Usage: concord-clang SOURCE_ROOT SCOPE_PREFIXES OUTPUT SOURCE [CLANG_FLAGS...]\n"; return 2; }
  sourceRoot = argv[1]; scope = argv[2]; outputFile = argv[3];
  std::vector<std::string> flags;
  for (int i = 5; i < argc; ++i) flags.push_back(argv[i]);
  FixedCompilationDatabase database(sourceRoot, flags);
  ClangTool tool(database, {argv[4]});
  CaptureDiagnostics capture; tool.setDiagnosticConsumer(&capture);
  int status = tool.run(newFrontendActionFactory<Action>().get());
  J::Array availableFunctions;
  for (auto &value : functions) {
    const auto *row = value.getAsObject();
    auto id = row ? row->getString("id") : std::nullopt;
    if (!id || !ambiguousFunctionSymbols.count(id->str()))
      availableFunctions.push_back(std::move(value));
  }
  functions = std::move(availableFunctions);
  J::Object root{{"schema", "concord-native-cfg-v1"}, {"source", argv[4]}, {"source_root", sourceRoot},
                 {"valid", status == 0}, {"extraction_complete", status == 0 && !invalidCFG}, {"symbol_identity", "clang_linkage_per_translation_unit_v1"}, {"functions", std::move(functions)},
                 {"global_declarations", std::move(globalDeclarations)},
                 {"global_initializers", std::move(globalInitializers)}, {"constant_enum_initializers", std::move(constantEnumInitializers)}, {"diagnostics", std::move(diagnostics)}};
  std::error_code ec;
  llvm::raw_fd_ostream out(outputFile, ec);
  if (ec) { llvm::errs() << ec.message(); return 3; }
  out << llvm::formatv("{0:2}", J::Value(std::move(root))) << "\n";
  return status ? 1 : 0;
}
