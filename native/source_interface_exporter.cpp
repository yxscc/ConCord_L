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
#include <llvm/ADT/DenseMap.h>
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
static J::Array aggregateInitializers, functionDeclarations;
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
  std::map<const Expr *, unsigned> expressionIds;
  std::map<const LambdaExpr *, const VarDecl *> lambdaOwners;
  std::map<std::string, const FunctionDecl *> referencedFunctions;
  std::map<std::string, std::string> definitionStates;
  std::set<std::string> closureAllowed, emittedFunctions, emittedAggregates;
  unsigned additionalDefinitions = 0;
  static constexpr unsigned ClosureBudget = 256;
  static constexpr unsigned AggregateSlotBudget = 512;

  std::string expressionId(const Expr *expr) {
    auto inserted = expressionIds.emplace(expr, expressionIds.size());
    return translationUnit() + ":expr:" + std::to_string(inserted.first->second) + ":" + temporaryKey(expr);
  }
  std::string valueCategory(const Expr *expr) const {
    if (!expr) return "unknown";
    return expr->isLValue() ? "lvalue" : expr->isXValue() ? "xvalue" : "prvalue";
  }
  void requestDefinition(const FunctionDecl *decl) {
    if (decl) referencedFunctions.emplace(symbol(decl), decl);
  }
  bool projectDefinition(const FunctionDecl *decl) const {
    if (!decl || sm.isInSystemHeader(sm.getExpansionLoc(decl->getLocation()))) return false;
    const std::string path = file(decl->getLocation());
    if (path.empty()) return false;
    // file() makes files inside SOURCE_ROOT relative. Same-project generated
    // headers may live beside SOURCE_ROOT in the retained closure/build tree.
    if (path.front() != '/') return true;
    size_t slash = sourceRoot.find_last_of('/');
    if (slash == std::string::npos) return false;
    std::string project = sourceRoot.substr(0, slash + 1);
    return path.compare(0, project.size(), project) == 0;
  }
  J::Object captureReference(const CXXRecordDecl *record, const ValueDecl *decl, bool isThis) {
    llvm::DenseMap<const ValueDecl *, FieldDecl *> fields;
    FieldDecl *thisField = nullptr;
    record->getCaptureFields(fields, thisField);
    FieldDecl *field = isThis ? thisField : fields.lookup(decl);
    if (!field) return J::Object{{"kind", "unknown"}, {"text", "capture field unavailable"}};
    unsigned index = 0;
    for (auto *candidate : record->fields()) { if (candidate == field) break; ++index; }
    const std::string closureType = canonicalSymbol(record);
    J::Object row{{"kind", "capture"}, {"capture_id", closureType + ":capture:" + std::to_string(index)},
                  {"closure_type_id", closureType}, {"field", J::Object{{"id", symbol(field)}, {"name", field->getNameAsString()}}},
                  {"is_this", isThis}, {"type", typeName(field->getType())}};
    if (decl) row["decl"] = symbol(decl);
    return row;
  }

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
  J::Object initializationTarget(QualType type) {
    if (type.isNull()) return J::Object{{"category", "unknown"}};
    const CXXRecordDecl *record = type->getAsCXXRecordDecl();
    const CXXRecordDecl *definition = record ? record->getDefinition() : nullptr;
    const bool aggregate = type->isArrayType() || (definition && definition->isAggregate());
    const bool aggregateKnown = !type->isDependentType() && (!record || definition);
    J::Object result{{"type", typeName(type)}, {"canonical_type", typeName(type.getCanonicalType())},
                     {"is_reference", type->isReferenceType()}, {"is_scalar", type->isScalarType()},
                     {"aggregate_known", aggregateKnown}, {"is_array", type->isArrayType()},
                     {"is_dependent", type->isDependentType()},
                     {"category", type->isReferenceType() ? "reference" :
                                  type->isDependentType() ? "unknown" :
                                  type->isScalarType() ? "scalar" : !aggregateKnown ? "unknown_record" : aggregate ? "aggregate" :
                                  record ? "non_aggregate_record" : "other"}};
    if (aggregateKnown) result["is_aggregate"] = aggregate;
    if (record) {
      result["record"] = symbol(record);
      result["record_definition_available"] = definition != nullptr;
    }
    return result;
  }
  J::Value value(const Expr *expr) {
    J::Value result = valueImpl(expr);
    if (expr) if (auto *object = result.getAsObject()) {
      (*object)["expr_id"] = expressionId(expr);
      (*object)["value_category"] = valueCategory(expr);
      (*object)["type"] = typeName(expr->getType());
      (*object)["canonical_type"] = typeName(expr->getType().getCanonicalType());
      if (const auto *member = dyn_cast<MemberExpr>(expr->IgnoreParenImpCasts()))
        (*object)["canonical_id"] = canonicalSymbol(member->getMemberDecl());
      (*object)["pointer_like"] = pointerLike(expr);
      (*object)["scalar_value"] = !pointerLike(expr) &&
        (expr->getType()->isArithmeticType() || expr->getType()->isEnumeralType());
      QualType integerType = expr->getType();
      if (!integerType->isDependentType() && !integerType->isIncompleteType() &&
          (integerType->isIntegerType() || integerType->isEnumeralType())) {
        (*object)["integer_width_bits"] = (int64_t)ctx.getIntWidth(integerType);
        (*object)["integer_signed"] = integerType->isSignedIntegerOrEnumerationType();
        (*object)["integer_boolean"] = integerType->isBooleanType();
      }
      // Macro source ranges can be unavailable (e.g. NULL becomes the text
      // "IntegerLiteral"). Preserve compiler facts, never parse the spelling.
      // Evaluate the original expression, including its implicit conversions.
      if (auto kind = object->getString("kind"); kind && (*kind == "literal" || *kind == "constant_expression")) {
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
      J::Object result{{"kind", "cast"}, {"cast_kind", cast->getCastKindName()},
                        {"operand", value(cast->getSubExpr())}};
      if (kind == CK_Dynamic) {
        result["pointer_adjustment"] = J::Object{{"known", false}, {"reason", "runtime-dependent class pointer adjustment"}};
        return result;
      }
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
        if (!known) {
          result["pointer_adjustment"] = J::Object{{"known", false}, {"reason", "virtual or incomplete class pointer adjustment"}};
          return result;
        }
        if (kind == CK_BaseToDerived) offset = -offset;
        result["pointer_adjustment"] = J::Object{{"known", true}, {"offset_bits", offset}};
      }
      return result;
    }
    if (const auto *constant = dyn_cast<ConstantExpr>(expr)) return value(constant->getSubExpr());
    if (const auto *list = dyn_cast<InitListExpr>(expr)) {
      // Keep the semantic and syntactic forms distinct. Elements are structure,
      // never an assertion that a brace expression transparently aliases them.
      J::Array elements;
      for (unsigned index = 0; index < list->getNumInits(); ++index)
        elements.push_back(value(list->getInit(index)));
      J::Object result{{"kind", "init_list"}, {"ast_kind", "InitListExpr"},
                       {"expr_id", expressionId(list)},
                       {"init_list_expr_id", expressionId(list)},
                       {"form", list->isSemanticForm() ? "semantic" : "syntactic"},
                       {"target", initializationTarget(list->getType())},
                       {"elements", std::move(elements)},
                       {"num_elements", (int64_t)list->getNumInits()}, {"transparent", false}};
      if (const auto *semantic = list->getSemanticForm())
        result["semantic_form_expr_id"] = expressionId(semantic);
      if (const auto *syntactic = list->getSyntacticForm())
        result["syntactic_form_expr_id"] = expressionId(syntactic);
      if (const auto *filler = list->getArrayFiller()) result["array_filler"] = value(filler);
      if (list->getType()->isUnionType())
        if (const auto *field = list->getInitializedFieldInUnion())
          result["initialized_union_field"] = symbol(field);
      return result;
    }
    if (const auto *list = dyn_cast<CXXStdInitializerListExpr>(expr))
      return J::Object{{"kind", "std_initializer_list"}, {"ast_kind", "CXXStdInitializerListExpr"},
                       {"target", initializationTarget(list->getType())},
                       {"backing_expression", value(list->getSubExpr())}, {"transparent", false}};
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
      if (!statementExpr->getSubStmt()->body_empty())
        if (const auto *last = dyn_cast<Expr>(statementExpr->getSubStmt()->body_back()))
          return J::Object{{"kind", "statement_expression"}, {"result", value(last)},
                           {"statement_count", (int64_t)statementExpr->getSubStmt()->size()},
                           {"effects_in_cfg", true}};
    }
    if (const auto *conditional = dyn_cast<ConditionalOperator>(expr))
      return J::Object{{"kind", "conditional"}, {"condition", conditionValue(conditional->getCond())},
                       {"true_value", value(conditional->getTrueExpr())},
                       {"false_value", value(conditional->getFalseExpr())}};
    if (const auto *trait = dyn_cast<UnaryExprOrTypeTraitExpr>(expr)) {
      J::Object result{{"kind", "constant_expression"},
                       {"trait", trait->getKind() == UETT_SizeOf ? "sizeof" : "other_type_trait"}};
      if (trait->isArgumentType()) result["argument_type"] = typeName(trait->getArgumentType().getCanonicalType());
      else result["argument"] = value(trait->getArgumentExpr());
      return result;
    }
    if (const auto *binary = dyn_cast<BinaryOperator>(expr))
      return J::Object{{"kind", "binary_value"},
                       {"operator", BinaryOperator::getOpcodeStr(binary->getOpcode()).str()},
                       {"left", value(binary->getLHS())}, {"right", value(binary->getRHS())},
                       {"assignment", binary->isAssignmentOp()}};
    if (auto *lambda = dyn_cast<LambdaExpr>(expr)) {
      J::Array captures;
      auto initializer = lambda->capture_init_begin();
      llvm::DenseMap<const ValueDecl *, FieldDecl *> fields;
      FieldDecl *thisField = nullptr;
      lambda->getLambdaClass()->getCaptureFields(fields, thisField);
      unsigned index = 0;
      bool complete = true;
      for (const auto &capture : lambda->captures()) {
        const Expr *source = initializer == lambda->capture_init_end() ? nullptr : *initializer++;
        const bool starThis = capture.getCaptureKind() == LCK_StarThis;
        std::string mode = capture.capturesThis() ? (starThis ? "star_this" : "this") :
                           capture.getCaptureKind() == LCK_ByRef ? "by_reference" :
                           capture.getCaptureKind() == LCK_ByCopy ? "by_value" : "unknown";
        const ValueDecl *captured = capture.capturesVariable() ? capture.getCapturedVar() : nullptr;
        const VarDecl *var = dyn_cast_or_null<VarDecl>(captured);
        FieldDecl *field = capture.capturesThis() ? thisField : captured ? fields.lookup(captured) : nullptr;
        J::Object item{{"is_this", capture.capturesThis()},
                       {"by_reference", capture.getCaptureKind() == LCK_ByRef},
                       {"value", value(source)}, {"source", value(source)}, {"mode", mode},
                       {"capture_kind", mode}, {"is_init_capture", var && var->isInitCapture()},
                       {"capture_id", canonicalSymbol(lambda->getLambdaClass()) + ":capture:" + std::to_string(index++)},
                       {"ownership", "unknown"}};
        if (field) {
          item["field"] = J::Object{{"id", symbol(field)}, {"name", field->getNameAsString()}};
          item["type"] = typeName(field->getType());
        } else { complete = false; item["field_unavailable"] = true; }
        if (capture.capturesVariable()) {
          item["decl"] = symbol(capture.getCapturedVar());
          item["name"] = capture.getCapturedVar()->getNameAsString();
          if (const auto *owner = declaringFunction(capture.getCapturedVar())) item["owner_function"] = symbol(owner);
        }
        captures.push_back(std::move(item));
      }
      requestDefinition(lambda->getCallOperator());
      J::Value closure = J::Object{{"kind", "temporary"}, {"key", expressionId(lambda)}};
      if (auto owner = lambdaOwners.find(lambda); owner != lambdaOwners.end())
        closure = J::Object{{"kind", "decl"}, {"id", symbol(owner->second)}, {"name", owner->second->getNameAsString()}};
      return J::Object{{"kind", "lambda"}, {"function", symbol(lambda->getCallOperator())},
                       {"target", symbol(lambda->getCallOperator())}, {"key", temporaryKey(lambda)},
                       {"closure_id", expressionId(lambda)}, {"closure_type_id", canonicalSymbol(lambda->getLambdaClass())},
                       {"closure", std::move(closure)}, {"captures", std::move(captures)},
                       {"closure_environment_supported", complete}, {"capture_environment_exported", true},
                       {"type", typeName(lambda->getType())}};
    }
    if (auto *d = dyn_cast<DeclRefExpr>(expr)) {
      const ValueDecl *decl = d->getDecl();
      if (const auto *function = dyn_cast<FunctionDecl>(decl)) requestDefinition(function);
      if (auto *constant = dyn_cast<EnumConstantDecl>(decl))
        return J::Object{{"kind", "enum_constant"}, {"id", symbol(constant)},
                         {"name", constant->getQualifiedNameAsString()},
                         {"value", (int64_t)constant->getInitVal().getSExtValue()}};
      J::Object result{{"kind", isa<FunctionDecl>(decl) ? "function" : "decl"},
                       {"id", symbol(decl)}, {"name", decl->getNameAsString()}, {"type", typeName(expr->getType())}};
      if (const auto *var = dyn_cast<VarDecl>(decl)) {
        const FunctionDecl *owner = declaringFunction(var);
        if (currentFunction && owner && (isa<ParmVarDecl>(var) || var->hasLocalStorage()) && !sameFunction(owner, currentFunction)) {
          if (const auto *method = dyn_cast<CXXMethodDecl>(currentFunction))
            if (method->getParent()->isLambda()) return captureReference(method->getParent(), var, false);
          return unsupportedCapture(expr, var, "reference to a variable declared in another function");
        }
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
            return captureReference(method->getParent(), nullptr, true);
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
      requestDefinition(c->getDirectCallee());
      auto inserted = callIds.emplace(c, callIds.size());
      std::string key = file(c->getExprLoc()) + ":" + std::to_string(sm.getFileOffset(sm.getExpansionLoc(c->getExprLoc()))) +
        ":call:" + std::to_string(inserted.first->second) + ":" + (c->getDirectCallee() ? symbol(c->getDirectCallee()) : "indirect");
      const FunctionDecl *callee = c->getDirectCallee();
      QualType returned = callee ? callee->getReturnType() : QualType();
      return J::Object{{"kind", "call_result"}, {"key", key}, {"type", typeName(expr->getType())},
                       {"returns_reference", callee && returned->isReferenceType()},
                       {"reference_kind", !callee ? "unknown" : returned->isLValueReferenceType() ? "lvalue" :
                                            returned->isRValueReferenceType() ? "rvalue" : "none"}};
    }
    if (auto *n = dyn_cast<CXXNewExpr>(expr))
      return J::Object{{"kind", "allocation"}, {"key", file(n->getExprLoc()) + ":" + std::to_string(sm.getFileOffset(sm.getExpansionLoc(n->getExprLoc())))},
                       {"type", typeName(n->getAllocatedType())}};
    if (auto *c = dyn_cast<CXXConstructExpr>(expr)) {
      J::Object result{{"kind", "constructed"}, {"type", typeName(c->getType())},
                       {"constructor", symbol(c->getConstructor())},
                       {"construction_kind", c->getConstructor()->isMoveConstructor() ? "move" :
                                               c->getConstructor()->isCopyConstructor() ? "copy" : "other"}};
      requestDefinition(c->getConstructor());
      J::Array args;
      for (auto *argument : c->arguments()) args.push_back(value(argument));
      result["args"] = std::move(args);
      result["expr_id"] = expressionId(c);
      result["construction_expr_id"] = expressionId(c);
      result["constructor_record"] = symbol(c->getConstructor()->getParent());
      result["list_initialization"] = c->isListInitialization();
      result["std_initializer_list_initialization"] = c->isStdInitListInitialization();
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
  J::Object interfaceFacts(const FunctionDecl *function) {
    J::Array declarations;
    unsigned total = 0;
    for (const FunctionDecl *decl : function->redecls()) {
      ++total;
      if (declarations.size() >= 64) continue;
      J::Object row = location(decl->getLocation());
      row["is_definition"] = decl->doesThisDeclarationHaveABody();
      row["system_header"] = sm.isInSystemHeader(sm.getExpansionLoc(decl->getLocation()));
      declarations.push_back(std::move(row));
    }
    J::Object result{{"schema", "concord-source-interface-metadata-v1"},
      {"formal_external_linkage", function->hasExternalFormalLinkage()},
      {"formal_linkage_value", (int64_t)function->getFormalLinkage()},
      {"externally_visible", function->isExternallyVisible()},
      {"declarations", std::move(declarations)},
      {"declaration_count", (int64_t)total},
      {"declarations_complete", total <= 64},
      {"access", "none"}, {"is_constructor", isa<CXXConstructorDecl>(function)},
      {"is_destructor", isa<CXXDestructorDecl>(function)},
      {"is_deleted", function->isDeleted()}, {"is_implicit", function->isImplicit()}};
    if (const auto *method = dyn_cast<CXXMethodDecl>(function)) {
      const auto *record = method->getParent();
      result["access"] = method->getAccess() == AS_public ? "public" :
        method->getAccess() == AS_protected ? "protected" : method->getAccess() == AS_private ? "private" : "none";
      result["record"] = symbol(record);
      result["record_name"] = record->getQualifiedNameAsString();
      result["record_formal_external_linkage"] = record->hasExternalFormalLinkage();
      result["static_method"] = method->isStatic();
      result["record_location"] = location(record->getLocation());
    }
    return result;
  }
  J::Array parameterFacts(const FunctionDecl *function) {
    J::Array parameters;
    unsigned index = 0;
    for (const auto *parameter : function->parameters()) {
      QualType type = parameter->getType();
      parameters.push_back(J::Object{{"id", symbol(parameter)}, {"name", parameter->getNameAsString()},
        {"index", (int64_t)index++}, {"type", typeName(type)},
        {"canonical_type", typeName(type.getCanonicalType())},
        {"reference_kind", type->isLValueReferenceType() ? "lvalue" : type->isRValueReferenceType() ? "rvalue" : "none"},
        {"pointer_like", type->isPointerType() || type->isReferenceType()},
        {"has_default_argument", parameter->hasDefaultArg()}, {"is_parameter_pack", parameter->isParameterPack()}});
    }
    return parameters;
  }
  J::Object callee(const FunctionDecl *function) {
    if (!function) return J::Object{{"callee", ""}, {"callee_name", "<indirect>"}};
    requestDefinition(function);
    J::Object result{{"callee", symbol(function)}, {"callee_name", function->getQualifiedNameAsString()}};
    result["callee_parameters"] = parameterFacts(function);
    result["callee_arity"] = (int64_t)function->getNumParams();
    result["callee_is_variadic"] = function->isVariadic();
    QualType returned = function->getReturnType();
    result["callee_return_type"] = typeName(returned);
    result["callee_returns_reference"] = returned->isReferenceType();
    result["callee_reference_kind"] = returned->isLValueReferenceType() ? "lvalue" : returned->isRValueReferenceType() ? "rvalue" : "none";
    result["callee_is_constructor"] = isa<CXXConstructorDecl>(function);
    result["callee_is_destructor"] = isa<CXXDestructorDecl>(function);
    if (auto *method = dyn_cast<CXXMethodDecl>(function)) {
      result["virtual_call"] = method->isVirtual();
      result["callee_static_method"] = method->isStatic();
      result["callee_record"] = symbol(method->getParent());
    }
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
    if (const auto *cast = dyn_cast<CastExpr>(stmt)) {
      row["expr_id"] = expressionId(cast);
      row["cast_kind"] = cast->getCastKindName();
      row["operand"] = value(cast->getSubExpr());
      row["value"] = value(cast);
      row["value_category"] = valueCategory(cast);
      if (cast->getCastKind() == CK_LValueToRValue) {
        row["kind"] = "access"; row["mode"] = "read";
        row["resource"] = value(cast->getSubExpr());
        row["implicit"] = "compiler_lvalue_to_rvalue";
        QualType type = cast->getSubExpr()->getType();
        if (!type->isDependentType() && !type->isIncompleteType() && !type->isVariablyModifiedType())
          row["memory_access_width_bits"] = (int64_t)ctx.getTypeSize(type);
      }
    } else if (auto *lambda = dyn_cast<LambdaExpr>(stmt)) {
      row["kind"] = "callable_construct";
      row["callable"] = value(lambda);
      row["expr_id"] = expressionId(lambda);
    } else if (auto *call = dyn_cast<CallExpr>(stmt)) {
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
      row["expr_id"] = expressionId(ctor);
      row["construction_expr_id"] = expressionId(ctor);
      row["construction_kind"] = ctor->getConstructor()->isMoveConstructor() ? "move" :
                                   ctor->getConstructor()->isCopyConstructor() ? "copy" : "other";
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
    } else if (const auto *assembly = dyn_cast<GCCAsmStmt>(stmt)) {
      row["kind"] = "asm";
      J::Array outputs, inputs, clobbers;
      for (unsigned i = 0; i < assembly->getNumOutputs(); ++i)
        outputs.push_back(J::Object{{"constraint", assembly->getOutputConstraint(i).str()},
                                    {"expression", value(assembly->getOutputExpr(i))}});
      for (unsigned i = 0; i < assembly->getNumInputs(); ++i)
        inputs.push_back(J::Object{{"constraint", assembly->getInputConstraint(i).str()},
                                   {"expression", value(assembly->getInputExpr(i))}});
      for (unsigned i = 0; i < assembly->getNumClobbers(); ++i)
        clobbers.push_back(assembly->getClobber(i).str());
      row["assembly"] = J::Object{{"dialect", "gnu"}, {"template", assembly->getAsmString()->getString().str()},
                                   {"volatile", assembly->isVolatile()}, {"simple", assembly->isSimple()},
                                   {"outputs", std::move(outputs)}, {"inputs", std::move(inputs)},
                                   {"clobbers", std::move(clobbers)}};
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
      if (mode == "read") { mode = "address"; row["location_only"] = true; }
      row["kind"] = mode == "address" ? "stmt" : "access";
      row["resource"] = value(array); row["mode"] = mode;
    } else if (auto *member = dyn_cast<MemberExpr>(stmt)) {
      if (isa<FieldDecl>(member->getMemberDecl())) {
        std::string mode = accessMode(member);
        if (mode == "read") { mode = "address"; row["location_only"] = true; }
        row["kind"] = mode == "address" ? "stmt" : "access";
        row["resource"] = value(member); row["mode"] = mode;
      }
    } else if (auto *ref = dyn_cast<DeclRefExpr>(stmt)) {
      if (isa<VarDecl>(ref->getDecl())) {
        std::string mode = accessMode(ref);
        if (mode == "read") { mode = "address"; row["location_only"] = true; }
        row["kind"] = mode == "address" ? "stmt" : "access"; row["resource"] = value(ref); row["mode"] = mode;
      }
    } else if (auto *unary = dyn_cast<UnaryOperator>(stmt)) {
      if (unary->isIncrementDecrementOp()) {
        row["kind"] = "access"; row["resource"] = value(unary->getSubExpr()); row["mode"] = "readwrite";
        row["operator"] = UnaryOperator::getOpcodeStr(unary->getOpcode()).str();
        row["value"] = value(unary);
        QualType type = unary->getSubExpr()->getType();
        if (type->isPointerType()) {
          QualType element = type->getPointeeType();
          J::Object step{{"direction", unary->isIncrementOp() ? 1 : -1}, {"element_type", typeName(element)}};
          if (!element->isIncompleteType() && !element->isDependentType() && !element->isVariablyModifiedType())
            step["element_size_bits"] = (int64_t)ctx.getTypeSize(element);
          row["pointer_step"] = std::move(step);
        }
      } else if (unary->getOpcode() == UO_Deref) {
        std::string mode = accessMode(unary);
        if (mode == "read") { mode = "address"; row["location_only"] = true; }
        row["kind"] = "stmt";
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
  bool callbackType(QualType type, unsigned depth = 0) const {
    if (type.isNull() || depth > 8 || type->isDependentType()) return false;
    if (type->isFunctionPointerType() || type->isMemberFunctionPointerType()) return true;
    if (type->isReferenceType()) return callbackType(type->getPointeeType(), depth + 1);
    if (const auto *array = ctx.getAsArrayType(type)) return callbackType(array->getElementType(), depth + 1);
    if (const auto *record = type->getAsRecordDecl())
      if (record->isCompleteDefinition())
        for (const auto *field : record->fields()) if (callbackType(field->getType(), depth + 1)) return true;
    return false;
  }
  struct InitStep { const FieldDecl *field; uint64_t index; bool isIndex; };
  J::Array initializerPath(const std::vector<InitStep> &path) {
    J::Array result;
    for (const auto &step : path) {
      if (step.isIndex) result.push_back(J::Object{{"kind", "index"}, {"index", (int64_t)step.index}});
      else result.push_back(J::Object{{"kind", "field"}, {"id", symbol(step.field)},
                                      {"name", step.field->getNameAsString()},
                                      {"is_mutable", step.field->isMutable()},
                                      {"is_reference", step.field->getType()->isReferenceType()},
                                      {"is_volatile", step.field->getType().isVolatileQualified()}});
    }
    return result;
  }
  const Expr *initializerCore(const Expr *expr) const {
    while (expr) {
      if (const auto *cleanup = dyn_cast<ExprWithCleanups>(expr)) expr = cleanup->getSubExpr();
      else if (const auto *constant = dyn_cast<ConstantExpr>(expr)) expr = constant->getSubExpr();
      else if (const auto *paren = dyn_cast<ParenExpr>(expr)) expr = paren->getSubExpr();
      else break;
    }
    return expr;
  }
  J::Value initializerLeaf(const Expr *expr, QualType type) {
    expr = initializerCore(expr);
    if (!expr || isa<ImplicitValueInitExpr>(expr) || isa<CXXScalarValueInitExpr>(expr)) {
      J::Object zero{{"kind", "literal"}, {"text", "0"}, {"type", typeName(type)}};
      if (type->isPointerType() || type->isMemberPointerType()) zero["constant_null"] = true;
      else if (type->isIntegralOrEnumerationType()) zero["constant_integer"] = "0";
      return zero;
    }
    if ((type->isPointerType() || type->isMemberPointerType()) &&
        expr->isNullPointerConstant(ctx, Expr::NPC_ValueDependentIsNotNull) != Expr::NPCK_NotNull)
      return J::Object{{"kind", "literal"}, {"text", "0"}, {"constant_null", true}, {"type", typeName(type)}};
    const Expr *entity = expr;
    while (const auto *cast = dyn_cast<ImplicitCastExpr>(entity)) {
      if (cast->getCastKind() != CK_FunctionToPointerDecay && cast->getCastKind() != CK_NoOp) break;
      entity = cast->getSubExpr()->IgnoreParens();
    }
    if (const auto *address = dyn_cast<UnaryOperator>(entity))
      if (address->getOpcode() == UO_AddrOf) entity = address->getSubExpr()->IgnoreParenImpCasts();
    if (const auto *reference = dyn_cast<DeclRefExpr>(entity))
      if (isa<FunctionDecl>(reference->getDecl())) return value(entity);
    Expr::EvalResult constant;
    if (type->isIntegralOrEnumerationType() && expr->EvaluateAsInt(constant, ctx)) {
      llvm::SmallString<32> number; constant.Val.getInt().toString(number, 10);
      return J::Object{{"kind", "literal"}, {"text", text(expr)},
                       {"constant_integer", number.str().str()}, {"type", typeName(type)}};
    }
    return value(expr);
  }
  void aggregateSlots(const Expr *expr, QualType type, std::vector<InitStep> &path,
                      J::Array &slots, bool &complete, unsigned depth = 0) {
    if (slots.size() >= AggregateSlotBudget || depth > 12) { complete = false; return; }
    expr = initializerCore(expr);
    const auto *list = dyn_cast_or_null<InitListExpr>(expr);
    if (list && list->isSyntacticForm() && list->getSemanticForm()) list = list->getSemanticForm();
    if (const auto *array = ctx.getAsConstantArrayType(type)) {
      const uint64_t count = array->getSize().getLimitedValue(AggregateSlotBudget + 1);
      uint64_t i = 0;
      for (; i < count && slots.size() < AggregateSlotBudget; ++i) {
        const Expr *element = list && i < list->getNumInits() ? list->getInit(i) :
                              list && list->hasArrayFiller() ? list->getArrayFiller() : nullptr;
        path.push_back({nullptr, i, true}); aggregateSlots(element, array->getElementType(), path, slots, complete, depth + 1); path.pop_back();
      }
      if (i < count) complete = false;
      return;
    }
    if (const auto *record = type->getAsRecordDecl()) {
      if (!record->isCompleteDefinition()) { complete = false; return; }
      if (const auto *cpp = dyn_cast<CXXRecordDecl>(record))
        if (cpp->getNumBases()) { complete = false; return; }
      // Non-aggregate constructors are represented by their real call/body,
      // never flattened as if positional arguments were fields.
      if (expr && !list && !isa<ImplicitValueInitExpr>(expr)) {
        slots.push_back(J::Object{{"path", initializerPath(path)},
          {"value", J::Object{{"kind", "unknown"}, {"text", "non-aggregate initializer"}}},
          {"provenance", location(expr->getExprLoc())}}); complete = false; return;
      }
      unsigned index = 0;
      const FieldDecl *active = record->isUnion() && list ? list->getInitializedFieldInUnion() : nullptr;
      for (const auto *field : record->fields()) {
        if (field->isUnnamedBitfield()) continue;
        if (record->isUnion() && active && field != active) continue;
        const Expr *element = list && index < list->getNumInits() ? list->getInit(index) : nullptr;
        ++index; path.push_back({field, 0, false}); aggregateSlots(element, field->getType(), path, slots, complete, depth + 1); path.pop_back();
        if (record->isUnion()) break;
      }
      return;
    }
    J::Value leaf = initializerLeaf(expr, type);
    std::string targetState = "unknown";
    const Expr *target = initializerCore(expr);
    if (!target || isa<ImplicitValueInitExpr>(target) || isa<CXXScalarValueInitExpr>(target) ||
        target->isNullPointerConstant(ctx, Expr::NPC_ValueDependentIsNotNull) != Expr::NPCK_NotNull) targetState = "null";
    else {
      while (const auto *cast = dyn_cast<ImplicitCastExpr>(target)) {
        if (cast->getCastKind() != CK_FunctionToPointerDecay && cast->getCastKind() != CK_NoOp) break;
        target = cast->getSubExpr()->IgnoreParens();
      }
      if (const auto *address = dyn_cast<UnaryOperator>(target))
        if (address->getOpcode() == UO_AddrOf) target = address->getSubExpr()->IgnoreParenImpCasts();
      if (const auto *reference = dyn_cast<DeclRefExpr>(target))
        if (isa<FunctionDecl>(reference->getDecl())) targetState = "function";
    }
    J::Object slot{{"path", initializerPath(path)}, {"value", std::move(leaf)},
                   {"is_reference", type->isReferenceType()}, {"is_volatile", type.isVolatileQualified()},
                   {"provenance", expr ? location(expr->getExprLoc()) : J::Object{{"implicit_zero", true}}}};
    if (callbackType(type)) slot["target_state"] = targetState;
    slots.push_back(std::move(slot));
  }
  void exportAggregate(VarDecl *var) {
    if (!var->getInit() || !callbackType(var->getType()) || !emittedAggregates.insert(symbol(var)).second) return;
    J::Array slots; std::vector<InitStep> path; bool complete = true;
    aggregateSlots(var->getInit(), var->getType(), path, slots, complete);
    J::Object row = location(var->getLocation());
    row["id"] = symbol(var); row["type"] = typeName(var->getType()); row["name"] = var->getQualifiedNameAsString();
    row["receiver"] = J::Object{{"kind", "decl"}, {"id", symbol(var)}, {"name", var->getNameAsString()}, {"type", typeName(var->getType())}};
    row["storage"] = var->isFileVarDecl() ? "file_scope" : var->isStaticLocal() ? "static_local" : "automatic";
    row["identity_scope"] = unitLocal(var) ? "translation_unit" : "program";
    row["translation_unit"] = translationUnit();
    row["is_const"] = var->getType().isConstQualified();
    row["is_volatile"] = var->getType().isVolatileQualified();
    row["initial_value_only"] = true;
    row["type_const_is_not_stability_proof"] = true;
    row["is_constant_initialization"] = var->getInit()->isConstantInitializer(ctx, false);
    row["owner_function"] = currentFunction ? symbol(currentFunction) : "";
    row["slots"] = std::move(slots); row["complete"] = complete;
    if (!complete) {
      row["unknown_slots"] = true;
      J::Object diagnostic = location(var->getLocation());
      diagnostic["code"] = "aggregate_initializer_incomplete"; diagnostic["severity"] = "warning";
      diagnostic["message"] = "Aggregate initializer shape/budget incomplete; unlisted target alternatives remain unknown";
      diagnostics.push_back(std::move(diagnostic));
    }
    aggregateInitializers.push_back(std::move(row));
  }
  bool VisitVarDecl(VarDecl *var) {
    if (var->getInit()) {
      const Expr *init = var->getInit()->IgnoreParenImpCasts();
      if (const auto *cleanup = dyn_cast<ExprWithCleanups>(init)) init = cleanup->getSubExpr();
      if (const auto *lambda = dyn_cast<LambdaExpr>(init)) lambdaOwners[lambda] = var;
      if (wanted(var->getLocation()) || currentFunction) exportAggregate(var);
    }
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
    if (!function->doesThisDeclarationHaveABody() ||
        (!wanted(function->getLocation()) && !closureAllowed.count(symbol(function))) || function->isDependentContext()) return true;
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
    result["export_basis"] = wanted(function->getLocation()) ? "scope_seed" : "referenced_visible_project_definition";
    result["interface_metadata"] = interfaceFacts(function);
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
    result["parameters"] = parameterFacts(function);
    J::Array interfaceParameters;
    unsigned parameterIndex = 0;
    for (const ParmVarDecl *parameter : function->parameters()) {
      QualType type = parameter->getType().getCanonicalType();
      bool pointer = type->isPointerType(), reference = type->isReferenceType();
      QualType valueType = pointer || reference ? type->getPointeeType() : type;
      J::Object row{{"index", (int64_t)parameterIndex++},
        {"canonical_type", typeName(type)}, {"pointer", pointer}, {"reference", reference}};
      if (const auto *recordType = valueType->getAs<RecordType>()) {
        const RecordDecl *record = recordType->getDecl();
        row["canonical_record_id"] = canonicalSymbol(record);
        row["canonical_record_name"] = record->getQualifiedNameAsString();
        row["record_formal_external_linkage"] = record->hasExternalFormalLinkage();
      }
      interfaceParameters.push_back(std::move(row));
    }
    result["interface_parameters"] = std::move(interfaceParameters);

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
          row["initializing_constructor"] = symbol(function);
          row["initialization_written"] = i->isWritten();
          row["initializer_expr_id"] = expressionId(i->getInit());
          // An initializer is a write, not a second constructor call. Preserve
          // compiler target/constructor identities alongside the existing CFG.
          row["value"] = value(i->getInit());
          if (const auto *ctor = dyn_cast_or_null<CXXConstructExpr>(initializerCore(i->getInit()))) {
            row["initializer_constructor"] = symbol(ctor->getConstructor());
            row["initializer_constructor_record"] = symbol(ctor->getConstructor()->getParent());
            row["initializer_construction_kind"] = ctor->getConstructor()->isMoveConstructor() ? "move" :
                                                     ctor->getConstructor()->isCopyConstructor() ? "copy" : "other";
          }
          if (i->isMemberInitializer()) {
            row["kind"] = "assign";
            row["implicit"] = "member_initializer";
            row["initialization_kind"] = "member";
            row["initialization_target"] = initializationTarget(i->getMember()->getType());
            row["initialization_field"] = symbol(i->getMember());
            row["target"] = J::Object{{"kind", "field"}, {"name", i->getMember()->getNameAsString()},
                                      {"id", symbol(i->getMember())}, {"base", J::Object{{"kind", "this"}}}};
          } else if (i->isBaseInitializer()) {
            row["kind"] = "assign";
            row["implicit"] = "base_initializer";
            row["initialization_kind"] = "base";
            row["initialization_target"] = initializationTarget(QualType(i->getBaseClass(), 0));
            row["initialization_virtual_base"] = i->isBaseVirtual();
            if (const auto *base = i->getBaseClass()->getAsCXXRecordDecl())
              row["target"] = J::Object{{"kind", "base_subobject"}, {"record", symbol(base)},
                                        {"base", J::Object{{"kind", "this"}}}};
          } else if (i->isDelegatingInitializer()) {
            row["implicit"] = "delegating_initializer";
            row["initialization_kind"] = "delegating";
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
    result["blocks"] = std::move(blocks); emittedFunctions.insert(symbol(function)); functions.push_back(std::move(result));
    currentFunction = nullptr;
    return true;
  }
  void exportReferencedClosure() {
    while (true) {
      std::vector<std::pair<std::string, const FunctionDecl *>> pending;
      for (const auto &item : referencedFunctions) if (!definitionStates.count(item.first)) pending.push_back(item);
      if (pending.empty()) break;
      for (const auto &item : pending) {
        const FunctionDecl *decl = item.second;
        const FunctionDecl *definition = decl->getDefinition();
        std::string state;
        if (ambiguousFunctionSymbols.count(item.first)) state = "ambiguous_symbol";
        else if (emittedFunctions.count(item.first)) state = "exported";
        else if (!definition || !definition->doesThisDeclarationHaveABody()) state = "missing_definition";
        else if (definition->isDependentContext()) state = "dependent_definition";
        else if (!projectDefinition(definition)) state = "system_or_external_definition";
        else if (additionalDefinitions >= ClosureBudget) state = "definition_closure_limit";
        else {
          ++additionalDefinitions; closureAllowed.insert(symbol(definition));
          VisitFunctionDecl(const_cast<FunctionDecl *>(definition));
          state = emittedFunctions.count(item.first) ? "exported" : "cfg_not_exported";
        }
        definitionStates[item.first] = state;
        J::Object row{{"id", item.first}, {"name", decl->getQualifiedNameAsString()},
                      {"signature", typeName(decl->getType())}, {"translation_unit", translationUnit()},
                      {"has_visible_definition", definition != nullptr}, {"status", state}};
        row["parameters"] = parameterFacts(decl);
        row["arity"] = (int64_t)decl->getNumParams();
        row["is_variadic"] = decl->isVariadic();
        row["return_type"] = typeName(decl->getReturnType());
        row["returns_reference"] = decl->getReturnType()->isReferenceType();
        row["reference_kind"] = decl->getReturnType()->isLValueReferenceType() ? "lvalue" : decl->getReturnType()->isRValueReferenceType() ? "rvalue" : "none";
        if (definition) row["definition"] = location(definition->getLocation());
        functionDeclarations.push_back(std::move(row));
        if (state == "missing_definition" || state == "definition_closure_limit" || state == "cfg_not_exported") {
          J::Object diagnostic = location(decl->getLocation());
          diagnostic["severity"] = "warning"; diagnostic["code"] = state;
          diagnostic["function"] = decl->getQualifiedNameAsString();
          diagnostic["message"] = "Referenced target retained without invented definition; available caller facts remain usable";
          diagnostics.push_back(std::move(diagnostic));
        }
      }
    }
  }
};

class Consumer : public ASTConsumer {
public:
  void HandleTranslationUnit(ASTContext &ctx) override {
    if (ctx.getDiagnostics().hasErrorOccurred()) return;
    Exporter exporter(ctx); exporter.TraverseDecl(ctx.getTranslationUnitDecl()); exporter.exportReferencedClosure();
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
  J::Array arguments;
  for (const auto &flag : flags) arguments.push_back(flag);
  unsigned scopeBodies = 0, referencedBodies = 0;
  for (const auto &entry : functions) {
    const auto *object = entry.getAsObject();
    auto basis = object ? object->getString("export_basis") : std::nullopt;
    if (basis && *basis == "referenced_visible_project_definition") ++referencedBodies;
    else ++scopeBodies;
  }
  J::Object root{{"schema", "concord-native-cfg-v1"}, {"facts_version", 2}, {"source", argv[4]}, {"source_root", sourceRoot},
                 {"valid", status == 0}, {"extraction_complete", status == 0 && !invalidCFG}, {"symbol_identity", "clang_linkage_per_translation_unit_v1"}, {"functions", std::move(functions)},
                 {"global_declarations", std::move(globalDeclarations)},
                 {"aggregate_initializers", std::move(aggregateInitializers)}, {"function_declarations", std::move(functionDeclarations)},
                 {"global_initializers", std::move(globalInitializers)}, {"constant_enum_initializers", std::move(constantEnumInitializers)}, {"diagnostics", std::move(diagnostics)},
                 {"compiler_context", J::Object{{"translation_unit", argv[4]}, {"scope_prefixes", scope}, {"arguments", std::move(arguments)}}},
                 {"closure_statistics", J::Object{{"scope_bodies", scopeBodies}, {"referenced_project_bodies", referencedBodies}, {"additional_body_budget", 256}}},
                 {"extensions", J::Object{{"aggregate_initializers", 1}, {"typed_values", 1}, {"lambda_capture_fields", 1}, {"referenced_definition_closure", 1}, {"constructor_initializer_values", 1}, {"structured_init_lists", 1}}}};
  std::error_code ec;
  llvm::raw_fd_ostream out(outputFile, ec);
  if (ec) { llvm::errs() << ec.message(); return 3; }
  out << llvm::formatv("{0:2}", J::Value(std::move(root))) << "\n";
  return status ? 1 : 0;
}
