from __future__ import annotations

import re
from typing import List

from .v4_ast import (
    ArgExpr,
    ArgPattern,
    BindingConstraint,
    BoundarySelector,
    CallSelector,
    Check,
    EventDecl,
    Expr,
    MemSelector,
    MemberExpr,
    NameExpr,
    PlaceholderExpr,
    PredicateCall,
    Primitive,
    Spec,
    Topology,
    Pattern,
    GuardDecl,
)


class V4DSLParser:
    def __init__(self) -> None:
        self.tokens: List[str] = []
        self.pos = 0

    def parse(self, text: str) -> Spec:
        self.tokens = self._tokenize(text)
        self.pos = 0
        spec = Spec()

        while self.pos < len(self.tokens):
            tok = self.tokens[self.pos]
            if tok.startswith("topology "):
                spec.topologies.append(self._parse_topology())
            elif tok.startswith("pattern "):
                spec.patterns.append(self._parse_pattern())
            else:
                self.pos += 1
        return spec

    def _tokenize(self, text: str) -> List[str]:
        tokens: List[str] = []
        buf: List[str] = []
        in_str = False
        escape = False
        paren = 0
        i = 0

        def flush():
            s = "".join(buf).strip()
            if s:
                tokens.append(s)
            buf.clear()

        while i < len(text):
            ch = text[i]

            # line comment
            if not in_str and ch == "/" and i + 1 < len(text) and text[i + 1] == "/":
                while i < len(text) and text[i] != "\n":
                    i += 1
                continue

            if in_str:
                buf.append(ch)
                if escape:
                    escape = False
                elif ch == "\\":
                    escape = True
                elif ch == '"':
                    in_str = False
                i += 1
                continue

            if ch == '"':
                in_str = True
                buf.append(ch)
                i += 1
                continue

            if ch == "(":
                paren += 1
                buf.append(ch)
                i += 1
                continue

            if ch == ")":
                paren = max(0, paren - 1)
                buf.append(ch)
                i += 1
                continue

            if paren == 0 and ch in "{};":
                flush()
                if ch in "{}":
                    tokens.append(ch)
                i += 1
                continue

            if ch == "\n":
                if paren == 0:
                    # 检查下一个非空字符是否是 "or matches"，如果是则不 flush
                    lookahead = text[i+1:].lstrip()
                    if lookahead.startswith("or matches") or lookahead.startswith("or\n") or lookahead.startswith("or "):
                        buf.append(" ")
                    else:
                        flush()
                else:
                    buf.append(" ")
                i += 1
                continue

            buf.append(ch)
            i += 1

        flush()
        return tokens

    def _parse_topology(self) -> Topology:
        header = self.tokens[self.pos]
        name = re.match(r"topology\s+([A-Za-z_]\w*)", header).group(1)
        self.pos += 1  # move past header
        self._expect("{")
        topo = Topology(name=name)
        self.pos += 1

        while self.pos < len(self.tokens):
            tok = self.tokens[self.pos]
            if tok == "}":
                self.pos += 1
                return topo
            if tok.startswith("primitive "):
                topo.primitives.append(self._parse_primitive())
            else:
                self.pos += 1
        return topo

    def _parse_primitive(self) -> Primitive:
        header = self.tokens[self.pos]
        kind = re.match(r"primitive\s+([A-Za-z_]\w*)", header).group(1)
        self.pos += 1
        self._expect("{")
        self.pos += 1

        prim = Primitive(kind=kind)
        while self.pos < len(self.tokens):
            tok = self.tokens[self.pos]
            if tok == "}":
                self.pos += 1
                return prim

            if ":" in tok:
                key, val = [x.strip() for x in tok.split(":", 1)]
                if key == "trigger":
                    prim.trigger = self._parse_selector(val)
                elif key == "target":
                    prim.target = self._parse_selector(val)
                elif key == "source":
                    prim.source = self._parse_selector(val)
                elif key == "pre":
                    prim.pre = self._parse_selector(val)
                elif key == "post":
                    prim.post = self._parse_selector(val)
                elif key == "data_flow":
                    prim.data_flow = self._parse_expr(val)
            self.pos += 1
        return prim

    def _parse_pattern(self) -> Pattern:
        header = self.tokens[self.pos]
        name = re.match(r"pattern\s+([A-Za-z_]\w*)", header).group(1)
        self.pos += 1
        self._expect("{")
        self.pos += 1

        pattern = Pattern(name=name)
        while self.pos < len(self.tokens):
            tok = self.tokens[self.pos]
            if tok == "}":
                self.pos += 1
                return pattern

            if tok.startswith("use_topology"):
                _, val = tok.split(":", 1)
                pattern.use_topology = val.strip()
                self.pos += 1
                continue

            if tok.startswith("event "):
                pattern.events.append(self._parse_event_decl(tok))
                self.pos += 1
                continue
            if tok.startswith("guard "):
                pattern.guards.append(self._parse_guard_decl(tok))
                self.pos += 1
                continue

            if tok == "check":
                pattern.check = self._parse_check()
                continue

            self.pos += 1
        return pattern

    def _parse_event_decl(self, tok: str) -> EventDecl:
        # event Name matches X or matches Y
        m = re.match(r"event\s+([A-Za-z_]\w*)\s+matches\s+(.+)", tok)
        name = m.group(1)
        rest = m.group(2)
        parts = [p.strip() for p in rest.split("or matches")]
        selectors = [self._parse_selector(p) for p in parts]
        return EventDecl(name=name, selectors=selectors)

    def _parse_guard_decl(self, tok: str) -> GuardDecl:
        # guard Name protects ActionEvent when GuardEvent [on <expr>]
        m = re.match(
            r"guard\s+([A-Za-z_]\w*)\s+protects\s+([A-Za-z_]\w*)\s+when\s+([A-Za-z_]\w*)(?:\s+on\s+(.+))?$",
            tok,
        )
        if not m:
            raise ValueError(f"guard 表达式无法解析: {tok}")
        name = m.group(1)
        action = m.group(2)
        guard = m.group(3)
        obj_expr = m.group(4)
        return GuardDecl(
            name=name,
            action_event=action,
            guard_event=guard,
            object_expr=self._parse_expr(obj_expr) if obj_expr else None,
        )

    def _parse_check(self) -> Check:
        self.pos += 1  # skip "check"
        self._expect("{")
        self.pos += 1

        # 收集 check 块内的所有 token 直到遇到 "}"
        expr_tokens = []
        while self.pos < len(self.tokens):
            tok = self.tokens[self.pos]
            if tok == "}":
                break
            expr_tokens.append(tok)
            self.pos += 1

        self._expect("}")
        self.pos += 1

        # 合并所有 token，用空格连接（支持多行谓词）
        expr = " ".join(expr_tokens)

        predicates = []
        constraints = []
        
        # 支持 "and" 和 "or" 连接符，也支持多行（隐式 and）
        # 将表达式按 or 分割，每个 or 分支内的多个谓词视为 and
        or_parts = [p.strip() for p in re.split(r"\bor\b", expr) if p.strip()]
        
        for or_part in or_parts:
            # 在每个 or 分支内，按 and 或谓词边界分割
            # 支持: "pred1(A, B) and pred2(B, C)" 或 "pred1(A, B) pred2(B, C)"
            and_parts = re.split(r"\band\b", or_part)
            
            for p in and_parts:
                p = p.strip()
                if not p:
                    continue
                
                # 解析 binding 约束:
                # not_equal($a, $b), equal($a, $b), same_obj($a, $b), not_same_obj($a, $b)
                # contains($container, $member): $member 是 $container 的成员字段
                # member_of($member, $container): $member 是 $container 的成员字段（反向语义）
                # spawn_kind_is($callback, "timer"): 约束 callback 来源类型
                constraint_pattern = r"(not_equal|equal|same_obj|not_same_obj|contains|member_of|spawn_kind_is)\s*\(\s*([^,]+?)\s*,\s*([^)]+?)\s*\)"
                for m in re.finditer(constraint_pattern, p):
                    kind = m.group(1)
                    left_expr = self._parse_expr(m.group(2).strip())
                    right_expr = self._parse_expr(m.group(3).strip())
                    constraints.append(BindingConstraint(kind=kind, left=left_expr, right=right_expr))
                    
                # 提取所有谓词调用（一个 and_part 可能包含多个连续谓词）
                # 支持二元谓词 pred(A, B) 和三元谓词 pred(A, B, C)
                # 排除约束关键字
                
                # 先尝试匹配三元谓词 (如 bracketed_by(A, B, C))
                ternary_pattern = r"(not\s+|!\s*|unless\s+)?([A-Za-z_]\w*)\s*\(\s*([A-Za-z_]\w*)\s*,\s*([A-Za-z_]\w*)\s*,\s*([A-Za-z_]\w*)\s*\)"
                ternary_matches = set()
                for m in re.finditer(ternary_pattern, p):
                    ternary_matches.add(m.start())
                    negated = bool(m.group(1))
                    pred_name = m.group(2)
                    if pred_name in ("not_equal", "equal", "same_obj", "not_same_obj", "contains", "member_of", "spawn_kind_is"):
                        continue
                    left = m.group(3)
                    right = m.group(4)
                    third = m.group(5)
                    predicates.append(PredicateCall(name=pred_name, left=left, right=right, negated=negated, third=third))
                
                # 再匹配二元谓词，排除已匹配的三元谓词位置
                pred_pattern = r"(not\s+|!\s*|unless\s+)?([A-Za-z_]\w*)\s*\(\s*([A-Za-z_]\w*)\s*,\s*([A-Za-z_]\w*)\s*\)"
                for m in re.finditer(pred_pattern, p):
                    if m.start() in ternary_matches:
                        continue
                    negated = False
                    neg_prefix = m.group(1)
                    if neg_prefix:
                        negated = True
                    pred_name = m.group(2)
                    # 跳过约束关键字
                    if pred_name in ("not_equal", "equal", "same_obj", "not_same_obj", "contains", "member_of", "spawn_kind_is"):
                        continue
                    left = m.group(3)
                    right = m.group(4)
                    predicates.append(PredicateCall(name=pred_name, left=left, right=right, negated=negated))
        
        return Check(predicates=predicates, constraints=constraints)

    def _parse_selector(self, text: str):
        text = text.strip()
        if text.startswith("call("):
            return self._parse_call_selector(text)
        if text.startswith("read(") or text.startswith("write(") or text.startswith("access("):
            kind = text[: text.index("(")].strip()
            inner = text[text.index("(") + 1 : text.rindex(")")]
            return MemSelector(kind=kind, expr=self._parse_expr(inner))
        if text.startswith("entry(") or text.startswith("exit("):
            kind = text[: text.index("(")].strip()
            inner = text[text.index("(") + 1 : text.rindex(")")]
            return BoundarySelector(kind=kind, expr=self._parse_expr(inner))
        raise ValueError(f"未知 EventSelector: {text}")

    def _parse_call_selector(self, text: str) -> CallSelector:
        m = re.match(r'call\(\s*"([^"]+)"\s*(?:,(.*))?\)$', text)
        if not m:
            raise ValueError(f"call 解析失败: {text}")
        name_pattern = m.group(1)
        args_str = (m.group(2) or "").strip()
        args: List[ArgPattern] = []
        if args_str:
            for a in self._split_args(args_str):
                if a == "_":
                    args.append(ArgPattern())
                else:
                    args.append(ArgPattern(expr=self._parse_expr(a)))
        return CallSelector(name_pattern=name_pattern, args=args)

    def _parse_expr(self, text: str) -> Expr:
        t = text.strip()
        m = re.match(r"arg\[(\d+)\]$", t)
        if m:
            return ArgExpr(index=int(m.group(1)))
        if "->" in t:
            base, field = t.split("->", 1)
            return MemberExpr(base=base.strip(), field=field.strip(), op="->")
        if "." in t:
            base, field = t.split(".", 1)
            return MemberExpr(base=base.strip(), field=field.strip(), op=".")
        if t.startswith("$"):
            return PlaceholderExpr(name=t[1:])
        return NameExpr(name=t)

    def _split_args(self, text: str) -> List[str]:
        parts: List[str] = []
        cur: List[str] = []
        depth = 0
        in_str = False
        escape = False
        for ch in text:
            if in_str:
                cur.append(ch)
                if escape:
                    escape = False
                elif ch == "\\":
                    escape = True
                elif ch == '"':
                    in_str = False
                continue
            if ch == '"':
                in_str = True
                cur.append(ch)
                continue
            if ch == "(":
                depth += 1
                cur.append(ch)
                continue
            if ch == ")":
                depth = max(0, depth - 1)
                cur.append(ch)
                continue
            if ch == "," and depth == 0:
                part = "".join(cur).strip()
                if part:
                    parts.append(part)
                cur = []
                continue
            cur.append(ch)
        last = "".join(cur).strip()
        if last:
            parts.append(last)
        return parts

    def _expect(self, token: str):
        if self.pos >= len(self.tokens) or self.tokens[self.pos] != token:
            got = self.tokens[self.pos] if self.pos < len(self.tokens) else "<eof>"
            raise ValueError(f"语法错误: 期望 '{token}'，实际 '{got}'")


def parse_v4_spec_text(text: str) -> Spec:
    return V4DSLParser().parse(text)


def parse_v4_spec_file(path: str) -> Spec:
    with open(path, "r", encoding="utf-8") as f:
        return parse_v4_spec_text(f.read())
