"""
Lightweight value-flow analysis utilities.

目标：
- 复用 C2Graph 的 DFG 边信息构建轻量级别名图
- 在事件配对阶段提供“可能同对象”过滤
- 采用保守语义：不确定时返回可能相关，避免召回下降
"""

from __future__ import annotations

import re
from collections import defaultdict
from dataclasses import dataclass, field
from typing import Dict, Iterable, List, Optional, Set, Tuple

from concord.cpg.cpg import CPG
from concord.cpg.edge import Edge, EdgeType
from concord.cpg.node import Node
from concord.acpg.event_mapper import extract_call_args, normalize_bind_value


_IDENT_RE = re.compile(r"\b[A-Za-z_]\w*\b")
_MEMBER_RE = re.compile(r"\b([A-Za-z_]\w*)\s*(->|\.)\s*([A-Za-z_]\w*)\b")
_ASSIGN_RE = re.compile(r"(?<![=!<>])=(?![=])")
_CALL_NAME_RE = re.compile(r"^\s*([A-Za-z_]\w*)\s*\(")
_KW = {
    "if",
    "else",
    "for",
    "while",
    "switch",
    "case",
    "default",
    "return",
    "sizeof",
    "struct",
    "union",
    "enum",
    "typedef",
    "static",
    "extern",
    "const",
    "volatile",
    "unsigned",
    "signed",
    "int",
    "long",
    "short",
    "char",
    "float",
    "double",
    "void",
    "true",
    "false",
    "null",
}


@dataclass
class _UnionFind:
    parent: Dict[str, str] = field(default_factory=dict)
    rank: Dict[str, int] = field(default_factory=dict)

    def find(self, x: str) -> str:
        p = self.parent.get(x)
        if p is None:
            self.parent[x] = x
            self.rank[x] = 0
            return x
        if p != x:
            self.parent[x] = self.find(p)
        return self.parent[x]

    def union(self, a: str, b: str) -> None:
        ra = self.find(a)
        rb = self.find(b)
        if ra == rb:
            return
        ra_rank = self.rank.get(ra, 0)
        rb_rank = self.rank.get(rb, 0)
        if ra_rank < rb_rank:
            self.parent[ra] = rb
        elif ra_rank > rb_rank:
            self.parent[rb] = ra
        else:
            self.parent[rb] = ra
            self.rank[ra] = ra_rank + 1


class ValueFlowGraph:
    """
    基于 DFG + 轻量规则的值流图。

    关键约束：
    - 优先保守（unknown -> may alias）
    - 不做强路径敏感分析
    - 仅用于预过滤事件对，不能替代最终谓词检查
    """

    def __init__(self, cpg: CPG):
        self.cpg = cpg
        self.uf = _UnionFind()
        self.symbol_to_nodes: Dict[str, Set[str]] = defaultdict(set)
        self.node_to_symbols: Dict[str, Set[str]] = defaultdict(set)
        self.node_to_anchor_keys: Dict[str, Set[str]] = defaultdict(set)
        self.func_params: Dict[str, List[str]] = {}
        self._alias_cache: Dict[Tuple[str, str, Tuple[str, ...]], bool] = {}
        self._build()

    # -------------------------
    # Public API
    # -------------------------

    def events_may_alias(
        self,
        a_node_id: str,
        a_binding: Dict[str, str],
        b_node_id: str,
        b_binding: Dict[str, str],
        shared_vars: Iterable[str],
    ) -> bool:
        vars_key = tuple(sorted(v for v in shared_vars if v))
        cache_key = (a_node_id, b_node_id, vars_key)
        cached = self._alias_cache.get(cache_key)
        if cached is not None:
            return cached

        a_node = self.cpg.find_node(a_node_id)
        b_node = self.cpg.find_node(b_node_id)
        if not a_node or not b_node:
            self._alias_cache[cache_key] = True
            return True

        for var in vars_key:
            a_classes = self._resolve_binding_classes(a_node, a_binding, var)
            b_classes = self._resolve_binding_classes(b_node, b_binding, var)

            # 保守语义：任一侧无法确定，则不据此过滤
            if not a_classes or not b_classes:
                continue
            if a_classes.isdisjoint(b_classes):
                self._alias_cache[cache_key] = False
                return False

        self._alias_cache[cache_key] = True
        return True

    def stats(self) -> Dict[str, int]:
        roots = {self.uf.find(k) for k in self.uf.parent.keys()}
        return {
            "symbol_count": len(self.symbol_to_nodes),
            "node_symbol_bindings": sum(len(v) for v in self.node_to_symbols.values()),
            "equiv_classes": len(roots),
            "anchored_nodes": len(self.node_to_anchor_keys),
        }

    # -------------------------
    # Build pipeline
    # -------------------------

    def _build(self) -> None:
        self._collect_function_params()
        self._collect_dfg_symbols()
        self._scan_assignments_for_alias()
        self._scan_member_access_anchors()
        self._scan_call_param_flow()

    def _collect_dfg_symbols(self) -> None:
        for edge in self.cpg.get_all_edges():
            if not self._is_dfg(edge):
                continue
            sym = self._edge_symbol(edge)
            if not sym:
                continue
            from_node = edge.from_node
            to_node = edge.to_node
            if from_node is None or to_node is None:
                continue

            from_key = self._scoped_key(from_node, sym)
            to_key = self._scoped_key(to_node, sym)
            if from_key and to_key:
                self.uf.union(from_key, to_key)

            self.symbol_to_nodes[sym].add(from_node.id)
            self.symbol_to_nodes[sym].add(to_node.id)
            self.node_to_symbols[from_node.id].add(sym)
            self.node_to_symbols[to_node.id].add(sym)
            if from_key:
                self.node_to_anchor_keys[from_node.id].add(from_key)
            if to_key:
                self.node_to_anchor_keys[to_node.id].add(to_key)

    def _scan_assignments_for_alias(self) -> None:
        for node in self.cpg.get_all_nodes():
            sig = (node.get_signature() or "").strip()
            if not sig or "=" not in sig:
                continue
            if "==" in sig or "!=" in sig:
                continue
            lhs, rhs = self._split_assignment(sig)
            if lhs is None or rhs is None:
                continue

            lhs_base = self._extract_base_symbol(lhs)
            rhs_base = self._extract_base_symbol(rhs)
            if not lhs_base or not rhs_base:
                continue

            lhs_key = self._scoped_key(node, lhs_base)
            rhs_key = self._scoped_key(node, rhs_base)
            if lhs_key and rhs_key:
                self.uf.union(lhs_key, rhs_key)
                self.node_to_anchor_keys[node.id].add(lhs_key)
                self.node_to_anchor_keys[node.id].add(rhs_key)

    def _scan_member_access_anchors(self) -> None:
        for node in self.cpg.get_all_nodes():
            sig = (node.get_signature() or "").strip()
            if not sig:
                continue
            for base, _op, _field in _MEMBER_RE.findall(sig):
                base_key = self._scoped_key(node, base)
                if base_key:
                    self.node_to_anchor_keys[node.id].add(base_key)
                # 兼容 field symbol 的情况：把 field 节点锚回 base 类
                field_key = self._scoped_key(node, _field)
                if base_key and field_key:
                    self.uf.union(base_key, field_key)

    def _scan_call_param_flow(self) -> None:
        for node in self.cpg.get_all_nodes():
            sig = (node.get_signature() or "").strip()
            if not sig:
                continue
            m = _CALL_NAME_RE.match(sig)
            if not m:
                continue
            callee = m.group(1)
            params = self.func_params.get(callee)
            if not params:
                continue

            args = extract_call_args(sig)
            if not args:
                continue

            caller_scope = self._node_scope(node)
            for idx, arg in enumerate(args):
                if idx >= len(params):
                    break
                arg_sym = self._extract_base_symbol(arg)
                if not arg_sym:
                    continue
                caller_key = self._scoped_key_from_scope(caller_scope, arg_sym)
                callee_key = self._scoped_key_from_scope(("", callee), params[idx])
                if caller_key and callee_key:
                    self.uf.union(caller_key, callee_key)
                    self.node_to_anchor_keys[node.id].add(caller_key)
                    self.node_to_anchor_keys[node.id].add(callee_key)

    def _collect_function_params(self) -> None:
        for fn in self.cpg.get_function_nodes():
            sig = (fn.get_signature() or "").strip()
            if not sig:
                continue
            fn_name = (fn.properties or {}).get("name") or (fn.properties or {}).get("functionDefName")
            if not fn_name:
                fn_name = self._extract_decl_name(sig)
            if not fn_name:
                continue
            params = self._extract_param_names(sig)
            self.func_params[str(fn_name)] = params

        # 兼容 function_nodes 索引不全：扫描全量节点
        if self.func_params:
            return
        for n in self.cpg.get_all_nodes():
            props = n.properties or {}
            fn_name = props.get("functionDefName")
            if not fn_name:
                continue
            sig = (n.get_signature() or "").strip()
            self.func_params[str(fn_name)] = self._extract_param_names(sig)

    # -------------------------
    # Resolve helpers
    # -------------------------

    def _resolve_binding_classes(self, node: Node, binding: Dict[str, str], var: str) -> Set[str]:
        raw = (binding or {}).get(var, "")
        out: Set[str] = set()

        # 1) 优先使用绑定表达式
        if raw:
            norm = normalize_bind_value(raw)
            for sym in self._extract_candidate_symbols(norm):
                key = self._scoped_key(node, sym)
                if not key:
                    continue
                out.add(self.uf.find(key))

        # 2) 绑定里拿不到时，退化到节点锚点
        if out:
            return out
        anchors = self.node_to_anchor_keys.get(node.id, set())
        if not anchors:
            return set()
        return {self.uf.find(k) for k in anchors}

    def _extract_candidate_symbols(self, expr: str) -> Set[str]:
        expr = (expr or "").strip()
        if not expr:
            return set()
        out: Set[str] = set()
        base = self._extract_base_symbol(expr)
        if base:
            out.add(base)
        for ident in _IDENT_RE.findall(expr):
            low = ident.lower()
            if low in _KW:
                continue
            out.add(ident)
        return out

    # -------------------------
    # String / scope utils
    # -------------------------

    def _is_dfg(self, edge: Edge) -> bool:
        et = edge.edge_type
        if isinstance(et, EdgeType):
            return et == EdgeType.DFG
        return str(et).upper() == "DFG"

    def _edge_symbol(self, edge: Edge) -> str:
        props = edge.properties or {}
        sym = props.get("symbol") or props.get("data") or ""
        if isinstance(sym, list) and sym:
            sym = sym[0]
        s = str(sym).strip()
        if not s:
            return ""
        # C2Graph symbol 通常是变量名；这里做轻量规范化
        s = s.replace(" ", "")
        return s

    def _split_assignment(self, sig: str) -> Tuple[Optional[str], Optional[str]]:
        m = _ASSIGN_RE.search(sig)
        if not m:
            return None, None
        lhs = sig[: m.start()].strip()
        rhs = sig[m.end() :].strip().rstrip(";")
        return lhs, rhs

    def _extract_base_symbol(self, expr: str) -> str:
        s = normalize_bind_value(expr or "")
        if not s:
            return ""
        # 去除函数调用场景：foo(bar) => foo 不可直接视作对象
        if "(" in s and ")" in s and s.find("(") < s.rfind(")"):
            # 尝试提取调用参数中的第一个可用 symbol
            args = extract_call_args(s)
            for arg in args:
                sym = self._extract_base_symbol(arg)
                if sym:
                    return sym
            return ""
        # p->x / p.x
        m = _MEMBER_RE.search(s)
        if m:
            return m.group(1)
        # 标识符
        ids = [i for i in _IDENT_RE.findall(s) if i.lower() not in _KW]
        if not ids:
            return ""
        return ids[0]

    def _node_scope(self, node: Optional[Node]) -> Tuple[str, str]:
        if not node:
            return "", ""
        props = node.properties or {}
        file = (props.get("belongFile") or props.get("file") or props.get("fileName") or "") or ""
        fn = (props.get("functionName") or props.get("function") or props.get("functionDefName") or "") or ""
        return str(file), str(fn)

    def _scoped_key(self, node: Optional[Node], symbol: str) -> str:
        return self._scoped_key_from_scope(self._node_scope(node), symbol)

    def _scoped_key_from_scope(self, scope: Tuple[str, str], symbol: str) -> str:
        symbol = (symbol or "").strip()
        if not symbol:
            return ""
        file, fn = scope
        # 优先函数作用域，文件为空时仍可稳定区分
        return f"{file}::{fn}::{symbol}"

    def _extract_decl_name(self, sig: str) -> str:
        m = _CALL_NAME_RE.match(sig)
        if not m:
            return ""
        return m.group(1)

    def _extract_param_names(self, sig: str) -> List[str]:
        args = extract_call_args(sig)
        if not args:
            return []
        names: List[str] = []
        for arg in args:
            # 形参声明里最后一个标识符通常是参数名
            ids = [i for i in _IDENT_RE.findall(arg) if i.lower() not in _KW]
            if not ids:
                names.append(f"arg{len(names)}")
                continue
            names.append(ids[-1])
        return names

