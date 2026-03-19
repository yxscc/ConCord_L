"""
Legacy ConCord 文本 DSL 解析器（旧版 DSLDesign.md）。

说明：
- 该文件用于保留历史实现（protocol_checker 等仍在使用）
- 新版重构（v0.9 Developer Specification）对应的 parser 在 `spec_parser.py`
"""

from __future__ import annotations

import re
from typing import List, Dict

from .legacy_spec_ast import (
    Spec,
    EventDecl,
    EdgeDecl,
    ContractDecl,
    EventCall,
    GateRule,
    RetireRule,
    HbRule,
    FileExistsRule,
    SourceSpan,
)


class SpecParseError(ValueError):
    pass


_RE_LINE_COMMENT = re.compile(r"//.*?$", re.MULTILINE)
_RE_HASH_COMMENT = re.compile(r"#.*?$", re.MULTILINE)


def _strip_comments(src: str) -> str:
    src = _RE_LINE_COMMENT.sub("", src)
    src = _RE_HASH_COMMENT.sub("", src)
    return src


def _split_params(s: str) -> List[str]:
    s = s.strip()
    if not s:
        return []
    return [p.strip() for p in s.split(",") if p.strip()]


def _split_ctx_list(s: str) -> List[str]:
    return [c.strip() for c in s.split(",") if c.strip()]


def _parse_event_call(s: str) -> EventCall:
    m = re.match(r"^\s*([A-Za-z_]\w*)\s*\((.*?)\)\s*$", s, re.DOTALL)
    if not m:
        raise SpecParseError(f"无法解析事件调用: {s!r}")
    name = m.group(1)
    args = _split_params(m.group(2))
    return EventCall(event_name=name, args=args)


def parse_spec_text(text: str) -> Spec:
    src = _strip_comments(text)

    events: Dict[str, EventDecl] = {}
    edges: Dict[str, EdgeDecl] = {}
    contracts: Dict[str, ContractDecl] = {}

    # --- event decls ---
    # 非贪婪匹配 block 内容；假设 event block 内不包含嵌套大括号
    for m in re.finditer(
        r"\bevent\s+([A-Za-z_]\w*)\s*\((.*?)\)\s*\{([\s\S]*?)\}",
        src,
        re.MULTILINE,
    ):
        name = m.group(1)
        params = _split_params(m.group(2))
        body = m.group(3)
        span = SourceSpan(m.start(), m.end())

        match_expr = ""
        kind = None
        ctxs = set()

        # properties are "key: value;" lines
        for prop in [p.strip() for p in body.split(";") if p.strip()]:
            pm = re.match(r"^\s*([A-Za-z_]\w*)\s*:\s*(.+)\s*$", prop, re.DOTALL)
            if not pm:
                raise SpecParseError(f"event {name}: 无法解析属性行: {prop!r}")
            key = pm.group(1)
            val = pm.group(2).strip()
            if key == "match":
                match_expr = val
            elif key == "kind":
                kind = val
            elif key == "in":
                ctxs = set(_split_ctx_list(val))
            else:
                raise SpecParseError(f"event {name}: 不支持的属性: {key}")

        if name in events:
            raise SpecParseError(f"重复的 event 定义: {name}")

        events[name] = EventDecl(
            name=name,
            params=params,
            match=match_expr,
            kind=kind,
            contexts=ctxs,
            span=span,
        )

    # --- edge decls ---
    for m in re.finditer(
        r"\bedge\s+([A-Za-z_]\w*)\s*:\s*async\s*\(\s*([A-Za-z_]\w*)\s*->\s*([A-Za-z_]\w*)\s*\)\s*;?",
        src,
        re.MULTILINE,
    ):
        name = m.group(1)
        src_ev = m.group(2)
        dst_ev = m.group(3)
        if name in edges:
            raise SpecParseError(f"重复的 edge 定义: {name}")
        edges[name] = EdgeDecl(name=name, src_event=src_ev, dst_event=dst_ev, span=SourceSpan(m.start(), m.end()))

    # --- contract decls ---
    for m in re.finditer(
        r"\bcontract\s+([A-Za-z_]\w*)\s*\((.*?)\)\s*\{([\s\S]*?)\}",
        src,
        re.MULTILINE,
    ):
        name = m.group(1)
        params = _split_params(m.group(2))
        body = m.group(3)
        span = SourceSpan(m.start(), m.end())

        rules = []
        for raw_rule in [r.strip() for r in body.split(";") if r.strip()]:
            # file_exists: "path"
            fm = re.match(r"^\s*file_exists\s*:\s*(.+?)\s*$", raw_rule, re.DOTALL)
            if fm:
                rules.append(FileExistsRule(path=fm.group(1).strip()))
                continue

            # gate: E(x) requires P
            gm = re.match(r"^\s*gate\s*:\s*(.+?)\s+requires\s+(.+)\s*$", raw_rule, re.DOTALL)
            if gm:
                call = _parse_event_call(gm.group(1))
                pred = gm.group(2).strip()
                rules.append(GateRule(call=call, predicate=pred))
                continue

            # retire: R(x) requires quiesce via D(x)
            rm = re.match(
                r"^\s*retire\s*:\s*(.+?)\s+requires\s+quiesce\s+via\s+(.+?)\s*$",
                raw_rule,
                re.DOTALL,
            )
            if rm:
                retire_call = _parse_event_call(rm.group(1))
                via_call = _parse_event_call(rm.group(2))
                rules.append(RetireRule(retire_call=retire_call, quiesce_via_call=via_call))
                continue

            # hb: A(x) before B(x) [via edgeName]
            hm = re.match(
                r"^\s*hb\s*:\s*(.+?)\s+before\s+(.+?)(?:\s+via\s+([A-Za-z_]\w*))?\s*$",
                raw_rule,
                re.DOTALL,
            )
            if hm:
                before = _parse_event_call(hm.group(1))
                after = _parse_event_call(hm.group(2))
                via_edge = hm.group(3)
                rules.append(HbRule(before=before, after=after, via_edge=via_edge))
                continue

            raise SpecParseError(f"contract {name}: 无法解析规则: {raw_rule!r}")

        if name in contracts:
            raise SpecParseError(f"重复的 contract 定义: {name}")
        contracts[name] = ContractDecl(name=name, params=params, rules=rules, span=span)

    return Spec(events=events, edges=edges, contracts=contracts)


def parse_spec_file(path: str) -> Spec:
    try:
        with open(path, "r", encoding="utf-8") as f:
            return parse_spec_text(f.read())
    except FileNotFoundError:
        raise
    except SpecParseError:
        raise
    except Exception as e:
        raise SpecParseError(f"解析 DSL 文件失败: {e}") from e

