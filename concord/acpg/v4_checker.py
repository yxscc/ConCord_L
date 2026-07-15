from __future__ import annotations

import os
import re
import json
from dataclasses import dataclass, field
from typing import Deque, Dict, Iterable, List, Optional, Set, Tuple
from collections import deque
import time

from concord.cpg.cpg import CPG
from concord.cpg.node import Node
from concord.cpg.edge import EdgeType
from concord.acpg.acpg_graph import ACPG
from concord.acpg.spawn_resolver import WorkTable, SpawnResolver
from concord.acpg.event_mapper import extract_call_args, normalize_bind_value
from concord.acpg.predicate_engine import V4PredicateEngine, PredicateResult
from concord.dsl.v4_ast import (
    ArgExpr,
    ArgPattern,
    BindingConstraint,
    BoundarySelector,
    CallSelector,
    Check,
    EventDecl,
    Expr,
    MemberExpr,
    MemSelector,
    NameExpr,
    PlaceholderExpr,
    PredicateCall,
    Primitive,
    Spec,
    Topology,
    Pattern,
    GuardDecl,
)


@dataclass(frozen=True)
class EventInstance:
    event: str
    node_id: str
    binding: Dict[str, str] = field(default_factory=dict)  # 所有 binding（兼容性）
    user_binding: Dict[str, str] = field(default_factory=dict)  # 用户显式定义的命名参数
    file: str = ""
    line: int = 0
    function: str = ""


@dataclass
class BugReport:
    kind: str
    message: str
    pattern: str
    predicate: str
    source_node_id: str
    sink_node_id: str
    path_node_ids: List[str] = field(default_factory=list)
    extra: Dict[str, object] = field(default_factory=dict)


def _node_loc(n: Node) -> Tuple[str, int, str]:
    props = n.properties or {}
    file = (props.get("belongFile") or props.get("file") or props.get("fileName") or "") or ""
    line = int(props.get("lineno") or props.get("line") or props.get("lineNumber") or 0)
    func = (props.get("functionName") or props.get("function") or "") or ""
    return file, line, func


def _strip_expr_quotes(text: str) -> str:
    if len(text) >= 2 and text[0] == text[-1] and text[0] in ("'", '"'):
        return text[1:-1]
    return text


def _signature_looks_like_function_entry(sig: str, fn_name: str) -> bool:
    sig = (sig or "").strip()
    if not fn_name or not sig.startswith(f"{fn_name}("):
        return False
    if "exit node" in sig.lower():
        return False
    if "(" not in sig or ")" not in sig:
        return False
    params = sig[sig.find("(") + 1 : sig.rfind(")")].strip()
    if not params:
        return False
    if params == "void":
        return True
    type_markers = (
        "*", "struct ", "union ", "enum ", "const ", "volatile ",
        "unsigned ", "signed ", "long ", "short ", "char ", "int ",
        "bool", "void ", "size_t", "__", "u8", "u16", "u32", "u64",
        "sk_buff",
    )
    return any(marker in params for marker in type_markers)


def _node_looks_like_function_def(n: Node, fn_name: str) -> bool:
    sig = (n.get_signature() or "").strip()
    if not fn_name:
        return False
    props = n.properties or {}
    raw_json = props.get("json") or ""
    if isinstance(raw_json, list):
        raw_json = " ".join(str(x) for x in raw_json)
    raw_json = str(raw_json)
    if '"_type":"FunctionDef"' not in raw_json:
        return False
    if sig.startswith(f"{fn_name}("):
        return True
    m = re.search(r'"func"\s*:\s*\{[^{}]*"id"\s*:\s*"([^"]+)"', raw_json)
    if not m:
        return False
    qualified = m.group(1)
    return qualified == fn_name or qualified.endswith(f"::{fn_name}")


def _function_def_name_from_node(n: Node) -> str:
    props = n.properties or {}
    raw_json = props.get("json") or ""
    if isinstance(raw_json, list):
        raw_json = " ".join(str(x) for x in raw_json)
    raw_json = str(raw_json)
    is_function_def = '"_type":"FunctionDef"' in raw_json
    if is_function_def:
        m = re.search(r'"func"\s*:\s*\{[^{}]*"id"\s*:\s*"([^"]+)"', raw_json)
        if m:
            return m.group(1)
    fn_name = props.get("functionDefName")
    if fn_name:
        return str(fn_name)
    sig = (n.get_signature() or "").strip()
    if is_function_def and "(" in sig:
        return _function_name_from_source_signature(sig) or sig[: sig.find("(")].strip()
    return ""


def _function_name_from_source_signature(sig: str) -> str:
    sig = re.sub(r"\s+", " ", (sig or "").strip())
    if "(" not in sig:
        return ""
    head = sig[: sig.find("(")].strip()
    m = re.search(r"((?:[A-Za-z_]\w*::)*(?:~)?[A-Za-z_]\w*)\s*$", head)
    if not m:
        return ""
    name = m.group(1)
    if name in {"if", "for", "while", "switch", "catch"}:
        return ""
    return name


class V4EventMatcher:
    def __init__(self, cpg: CPG):
        self.cpg = cpg
        self._member_re = re.compile(r"\b([A-Za-z_]\w*)\s*(->|\.)\s*([A-Za-z_]\w*)\b")
        self._ident_re = re.compile(r"\b[A-Za-z_]\w*\b")
        self._assign_re = re.compile(r"(?<![=!<>])=(?![=])")
        self._kw = {
            "if", "else", "for", "while", "do", "switch", "case", "default",
            "break", "continue", "return", "sizeof", "struct", "union", "enum",
            "typedef", "static", "extern", "const", "volatile", "unsigned",
            "signed", "int", "long", "short", "char", "float", "double", "void",
            "NULL", "true", "false",
        }

    def match_selector(self, ev_name: str, selector) -> List[EventInstance]:
        if isinstance(selector, CallSelector):
            return self._match_call(ev_name, selector)
        if isinstance(selector, MemSelector):
            return self._match_mem(ev_name, selector)
        if isinstance(selector, BoundarySelector):
            return self._match_boundary(ev_name, selector)
        return []

    def _match_call(self, ev_name: str, selector: CallSelector) -> List[EventInstance]:
        nodes = list(self.cpg.get_nodes_by_type("CallExpression"))
        if not nodes:
            nodes = list(self.cpg.get_all_nodes())

        pat = re.escape(selector.name_pattern).replace("\\*", ".*")
        func_re = re.compile(r"\b" + pat + r"\s*\(")
        out: List[EventInstance] = []
        seen: Set[Tuple[str, Tuple[Tuple[str, str], ...]]] = set()

        for n in nodes:
            sig = (n.get_signature() or "").strip()
            if not sig or not func_re.search(sig):
                continue
            if "*" not in selector.name_pattern and _signature_looks_like_function_entry(sig, selector.name_pattern):
                continue
            args = n.properties.get("arguments")
            if isinstance(args, list) and args:
                raw_args = [str(a) for a in args]
            else:
                raw_args = extract_call_args(sig)

            arg_variants = [raw_args]
            receiver = self._member_call_receiver(sig, selector.name_pattern)
            if receiver:
                arg_variants.append([receiver] + raw_args)

            for call_args in arg_variants:
                binding: Dict[str, str] = {}
                user_binding: Dict[str, str] = {}  # 用户显式定义的命名参数

                should_bind_default = selector.args is None or any(
                    isinstance(arg_pat, ArgPattern) and arg_pat.expr is not None
                    for arg_pat in (selector.args or [])
                )
                if should_bind_default:
                    for i, raw in enumerate(call_args):
                        binding[f"arg[{i}]"] = normalize_bind_value(raw)
                args_match = True
                for idx, arg_pat in enumerate(selector.args or []):
                    if idx >= len(call_args):
                        args_match = False
                        break
                    if not isinstance(arg_pat, ArgPattern) or arg_pat.expr is None:
                        continue
                    norm_val = normalize_bind_value(call_args[idx])
                    if not self._call_arg_pattern_matches(arg_pat.expr, norm_val):
                        args_match = False
                        break
                    name = self._expr_to_binding_name(arg_pat.expr)
                    if not name:
                        continue
                    binding[name] = norm_val
                    user_binding[name] = norm_val  # 记录用户定义的绑定
                    self._bind_member_placeholder_arg(arg_pat.expr, norm_val, binding, user_binding)
                if not args_match:
                    continue

                dedup_key = (n.id, tuple(sorted(user_binding.items())))
                if dedup_key in seen:
                    continue
                seen.add(dedup_key)

                file, line, func = _node_loc(n)
                out.append(EventInstance(event=ev_name, node_id=n.id, binding=binding, user_binding=user_binding, file=file, line=line, function=func))

        return out

    def _member_call_receiver(self, sig: str, name_pattern: str) -> Optional[str]:
        if "*" in name_pattern:
            return None
        pat = re.escape(name_pattern)
        m = re.search(
            r"([A-Za-z_]\w*(?:(?:->|\.)[A-Za-z_]\w*)*)\s*(?:->|\.)\s*"
            + pat
            + r"\s*\(",
            sig,
        )
        return m.group(1) if m else None

    def _call_arg_pattern_matches(self, expr: Expr, norm_val: str) -> bool:
        # Bare names and placeholders are binding variables in the DSL.  Member
        # placeholders are more specific: $dev->mutex should only match an
        # argument whose normalized shape ends in ->mutex and then bind dev.
        if isinstance(expr, MemberExpr) and expr.base.startswith("$"):
            return bool(self._extract_member_base(norm_val, expr.op, expr.field.strip()))
        return True

    def _bind_member_placeholder_arg(
        self,
        expr: Expr,
        norm_val: str,
        binding: Dict[str, str],
        user_binding: Dict[str, str],
    ) -> None:
        if not isinstance(expr, MemberExpr) or not expr.base.startswith("$"):
            return
        placeholder = expr.base[1:].strip()
        field = expr.field.strip()
        if not placeholder or not field:
            return
        base = self._extract_member_base(norm_val, expr.op, field)
        if not base:
            return
        binding[placeholder] = base
        user_binding[placeholder] = base

    def _extract_member_base(self, value: str, op: str, field: str) -> str:
        norm = normalize_bind_value(value)
        suffix = f"{op}{field}"
        if not norm.endswith(suffix):
            return ""
        base = norm[: -len(suffix)]
        return base.strip()

    def _is_plain_declaration(self, node: Node, lhs: Optional[str], rhs: Optional[str]) -> bool:
        raw_json = (node.properties or {}).get("json") or ""
        if isinstance(raw_json, list):
            raw_json = " ".join(str(x) for x in raw_json)
        is_decl = "Declaration" in (node.stmt_type or "") or '"_type":"Decl"' in str(raw_json)
        if not is_decl:
            return False
        return lhs is None and rhs is None

    def _match_mem(self, ev_name: str, selector: MemSelector) -> List[EventInstance]:
        nodes = list(self.cpg.get_all_nodes())
        out: List[EventInstance] = []

        if isinstance(selector.expr, PlaceholderExpr):
            return self._match_mem_placeholder(ev_name, selector.kind, selector.expr, nodes)

        if isinstance(selector.expr, MemberExpr) and selector.expr.base.startswith("$"):
            return self._match_mem_member_placeholder(ev_name, selector.kind, selector.expr, nodes)

        expr_text = self._expr_to_text(selector.expr)
        if not expr_text:
            return []
        expr_re = re.compile(r"\b" + re.escape(expr_text) + r"\b")

        for n in nodes:
            sig = (n.get_signature() or "").strip()
            if not sig or not expr_re.search(sig):
                continue
            lhs, rhs = self._split_assignment(sig)
            if self._is_plain_declaration(n, lhs, rhs):
                continue
            if selector.kind == "write":
                if lhs is None or not expr_re.search(lhs):
                    continue
            elif selector.kind == "read":
                if rhs is not None:
                    if not expr_re.search(rhs):
                        continue
                elif lhs is not None and expr_re.search(lhs):
                    continue
            binding: Dict[str, str] = {}
            user_binding: Dict[str, str] = {}
            name = self._expr_to_binding_name(selector.expr)
            if name:
                binding[name] = expr_text
                user_binding[name] = expr_text  # 用户定义的绑定
            file, line, func = _node_loc(n)
            out.append(EventInstance(event=ev_name, node_id=n.id, binding=binding, user_binding=user_binding, file=file, line=line, function=func))

        return out

    def _match_mem_member_placeholder(
        self,
        ev_name: str,
        kind: str,
        expr: MemberExpr,
        nodes: List[Node],
    ) -> List[EventInstance]:
        placeholder = expr.base[1:].strip()
        field = expr.field.strip()
        if not placeholder or not field:
            return []
        op_re = re.escape(expr.op)
        field_re = re.escape(field)
        member_re = re.compile(rf"\b([A-Za-z_]\w*)\s*{op_re}\s*{field_re}\b")

        out: List[EventInstance] = []
        seen: Set[Tuple[str, str]] = set()
        for n in nodes:
            sig = (n.get_signature() or "").strip()
            if not sig:
                continue
            lhs, rhs = self._split_assignment(sig)
            if self._is_plain_declaration(n, lhs, rhs):
                continue
            if kind == "write":
                if lhs is None or not member_re.search(lhs):
                    continue
            elif kind == "read":
                if rhs is not None and not member_re.search(rhs):
                    continue
            for m in member_re.finditer(sig):
                base = m.group(1)
                if not base:
                    continue
                key = (n.id, base)
                if key in seen:
                    continue
                seen.add(key)
                binding = {placeholder: base}
                user_binding = {placeholder: base}  # 用户定义的绑定
                file, line, func = _node_loc(n)
                out.append(EventInstance(event=ev_name, node_id=n.id, binding=binding, user_binding=user_binding, file=file, line=line, function=func))
        return out

    def _match_mem_placeholder(
        self,
        ev_name: str,
        kind: str,
        expr: PlaceholderExpr,
        nodes: List[Node],
    ) -> List[EventInstance]:
        name = expr.name.strip()
        if not name:
            return []
        out: List[EventInstance] = []
        seen: Set[Tuple[str, str]] = set()
        for n in nodes:
            sig = (n.get_signature() or "").strip()
            if not sig:
                continue
            lhs, rhs = self._split_assignment(sig)
            if self._is_plain_declaration(n, lhs, rhs):
                continue
            scope = sig
            if kind == "write":
                if lhs is None:
                    continue
                scope = lhs
            elif kind == "read":
                if rhs is not None:
                    scope = rhs
            members = [f"{b}{op}{f}" for b, op, f in self._member_re.findall(scope)]
            candidates = members
            if not candidates:
                candidates = [i for i in self._ident_re.findall(scope) if i not in self._kw]
            for cand in candidates:
                key = (n.id, cand)
                if key in seen:
                    continue
                seen.add(key)
                binding = {name: cand}
                user_binding = {name: cand}  # 用户定义的绑定
                file, line, func = _node_loc(n)
                out.append(EventInstance(event=ev_name, node_id=n.id, binding=binding, user_binding=user_binding, file=file, line=line, function=func))
        return out

    def _match_boundary(self, ev_name: str, selector: BoundarySelector) -> List[EventInstance]:
        fn_name = self._expr_to_text(selector.expr)
        out: List[EventInstance] = []

        # 如果是占位符 ($callback)，匹配所有 SPAWN 边的目标节点
        is_placeholder = isinstance(selector.expr, PlaceholderExpr)
        placeholder_name = selector.expr.name if is_placeholder else None

        if selector.kind == "entry":
            if is_placeholder:
                # 匹配所有 SPAWN 边的目标节点 (timer callback, workqueue handler 等)
                seen_ids = set()
                for node in self.cpg.get_all_nodes():
                    for edge in node.get_out_edges():
                        if edge.edge_type == EdgeType.SPAWN and edge.to_node:
                            target = edge.to_node
                            if target.id in seen_ids:
                                continue
                            seen_ids.add(target.id)
                            file, line, func = _node_loc(target)
                            binding = {placeholder_name: target.get_signature() or ""} if placeholder_name else {}
                            # 记录该 callback 的 spawn kind，供 spawn_kind_is 约束使用。
                            # 可能存在多个来源边，按优先级挑选一个最具体的 kind。
                            spawn_kinds: Set[str] = set()
                            for in_edge in target.get_in_edges():
                                if in_edge.edge_type != EdgeType.SPAWN:
                                    continue
                                kind = (in_edge.properties or {}).get("spawn_kind")
                                if kind:
                                    spawn_kinds.add(str(kind))
                            chosen_kind = "unknown"
                            for candidate in ("timer", "workqueue", "tasklet", "kthread", "pthread", "rcu", "srcu", "fptr"):
                                if candidate in spawn_kinds:
                                    chosen_kind = candidate
                                    break
                            if chosen_kind == "unknown" and spawn_kinds:
                                chosen_kind = sorted(spawn_kinds)[0]
                            if placeholder_name:
                                binding[f"{placeholder_name}.__spawn_kind"] = chosen_kind
                                binding["__spawn_kind"] = chosen_kind
                            user_binding = dict(binding)
                            out.append(EventInstance(event=ev_name, node_id=target.id, binding=binding, user_binding=user_binding, file=file, line=line, function=func))
            else:
                # 按名称匹配函数入口
                if not fn_name:
                    return []
                # 首先尝试 get_function_nodes()
                for fn in self.cpg.get_function_nodes():
                    name = (fn.properties or {}).get("name")
                    if str(name) != fn_name:
                        continue
                    file, line, func = _node_loc(fn)
                    out.append(EventInstance(event=ev_name, node_id=fn.id, binding={}, user_binding={}, file=file, line=line, function=func))
                # 如果没找到，扫描所有节点
                if not out:
                    for n in self.cpg.get_all_nodes():
                        props = n.properties or {}
                        name = props.get("functionDefName")
                        sig = n.get_signature() or ""
                        if (
                            (name and str(name) == fn_name)
                            or _signature_looks_like_function_entry(sig, fn_name)
                            or _node_looks_like_function_def(n, fn_name)
                        ):
                            file, line, func = _node_loc(n)
                            out.append(EventInstance(event=ev_name, node_id=n.id, binding={}, user_binding={}, file=file, line=line, function=func))
        else:
            # exit 匹配
            if not fn_name and not is_placeholder:
                return []
            for n in self.cpg.get_all_nodes():
                if "Return" not in (n.stmt_type or "") and "exit" not in (n.get_signature() or "").lower():
                    continue
                func_name = (n.properties or {}).get("functionName")
                if fn_name and func_name != fn_name:
                    continue
                file, line, func = _node_loc(n)
                out.append(EventInstance(event=ev_name, node_id=n.id, binding={}, user_binding={}, file=file, line=line, function=func))
        return out

    def _expr_to_text(self, expr: Expr) -> str:
        if isinstance(expr, NameExpr):
            return _strip_expr_quotes(expr.name)
        if isinstance(expr, MemberExpr):
            return f"{expr.base}{expr.op}{expr.field}"
        if isinstance(expr, PlaceholderExpr):
            return ""
        return ""

    def _split_assignment(self, sig: str) -> Tuple[Optional[str], Optional[str]]:
        m = self._assign_re.search(sig)
        if not m:
            return None, None
        lhs = sig[: m.start()]
        rhs = sig[m.end() :]
        return lhs, rhs

    def _expr_to_binding_name(self, expr: Expr) -> str:
        """
        将表达式转换为绑定名称。

        支持：
        - NameExpr: 直接返回名称
        - PlaceholderExpr: 返回占位符名称（不带 $）
        - ArgExpr: 返回 arg[index] 格式
        - MemberExpr: 返回 base->field 或 base.field 格式
        """
        if isinstance(expr, NameExpr):
            return expr.name
        if isinstance(expr, PlaceholderExpr):
            return expr.name
        if isinstance(expr, ArgExpr):
            return f"arg[{expr.index}]"
        if isinstance(expr, MemberExpr):
            return f"{expr.base}{expr.op}{expr.field}"
        return ""


class V4TopologyApplier:
    def __init__(self, cpg: CPG):
        self.cpg = cpg
        self.matcher = V4EventMatcher(cpg)
        self._func_name_to_def: Dict[str, Node] = {}
        self._return_nodes_by_func: Dict[str, List[Node]] = {}

    def apply(self, topo: Topology) -> None:
        resolver = SpawnResolver(self.cpg, spec=None)
        work_table = resolver.scan_work_table()
        # 扫描函数指针赋值（如 obj->callback = func）
        resolver.scan_fptr_assignments(work_table)
        for prim in topo.primitives:
            if prim.kind == "Fork":
                self._apply_fork(prim, work_table)
            elif prim.kind == "Join":
                self._apply_join(prim, work_table)
            elif prim.kind == "Ordering":
                self._apply_ordering(prim)

    def _apply_fork(self, prim: Primitive, work_table: WorkTable) -> None:
        if not prim.trigger or not prim.target:
            return
        if not isinstance(prim.trigger, CallSelector):
            return
        trigger_hits = self.matcher._match_call("__trigger__", prim.trigger)
        for inst in trigger_hits:
            trigger_node = self.cpg.find_node(inst.node_id)
            if not trigger_node:
                continue
            target_nodes = self._resolve_target_nodes(prim, inst, work_table)
            spawn_kind = self._infer_spawn_kind(prim)
            for tgt in target_nodes:
                self.cpg.add_edge_by_nodes(
                    trigger_node,
                    tgt,
                    edge_type=EdgeType.SPAWN,
                    properties={"spawn_kind": spawn_kind},
                )

    def _infer_spawn_kind(self, prim: Primitive) -> str:
        """根据 Fork primitive 的 trigger 名称推断 spawn kind。"""
        if not isinstance(prim.trigger, CallSelector):
            return "unknown"
        name = (prim.trigger.name_pattern or "").lower()
        if name in ("add_timer", "mod_timer", "timer_setup"):
            return "timer"
        if name in ("queue_work", "schedule_work", "queue_delayed_work", "schedule_delayed_work", "task_work_add"):
            return "workqueue"
        if name in ("tasklet_schedule",):
            return "tasklet"
        if name in ("kthread_create", "kthread_run"):
            return "kthread"
        if name in ("pthread_create",):
            return "pthread"
        if name in ("call_rcu",):
            return "rcu"
        if name in ("call_srcu",):
            return "srcu"
        return "unknown"

    def _apply_join(self, prim: Primitive, work_table: WorkTable) -> None:
        if not prim.trigger or not prim.source:
            return
        if not isinstance(prim.trigger, CallSelector):
            return
        trigger_hits = self.matcher._match_call("__join__", prim.trigger)
        for inst in trigger_hits:
            trigger_node = self.cpg.find_node(inst.node_id)
            if not trigger_node:
                continue
            src_nodes = self._resolve_source_nodes(prim, inst, work_table)
            for src in src_nodes:
                self.cpg.add_edge_by_nodes(src, trigger_node, edge_type=EdgeType.SYNC_BARRIER)

    def _apply_ordering(self, prim: Primitive) -> None:
        """
        应用 Ordering 原语，生成 SYNC_BARRIER 边。

        改进: 检查 pre 和 post 中的共享参数是否可能指向同一对象，
        而不是简单地做笛卡尔积。
        """
        if not prim.pre or not prim.post:
            return

        # 提取共享参数名 (如 primitive Ordering { pre: call("wake_up", wq); post: call("wait_event", wq, _); })
        shared_params = self._extract_shared_ordering_params(prim)

        pre_nodes = self.matcher.match_selector("__pre__", prim.pre)
        post_nodes = self.matcher.match_selector("__post__", prim.post)

        for p in pre_nodes:
            pn = self.cpg.find_node(p.node_id)
            if not pn:
                continue
            for q in post_nodes:
                qn = self.cpg.find_node(q.node_id)
                if not qn:
                    continue

                # 检查参数绑定是否兼容
                if shared_params and not self._ordering_params_may_alias(p, q, shared_params):
                    continue

                self.cpg.add_edge_by_nodes(pn, qn, edge_type=EdgeType.SYNC_BARRIER)

    def _extract_shared_ordering_params(self, prim: Primitive) -> List[Tuple[int, int, str]]:
        """
        提取 Ordering 原语中 pre 和 post 共享的参数。

        返回: [(pre_arg_index, post_arg_index, param_name), ...]
        例如: pre: call("wake_up", wq); post: call("wait_event", wq, _);
              返回 [(0, 0, "wq")]
        """
        if not isinstance(prim.pre, CallSelector) or not isinstance(prim.post, CallSelector):
            return []

        pre_args = prim.pre.args or []
        post_args = prim.post.args or []

        # 收集 pre 中的命名参数
        pre_params: Dict[str, int] = {}  # param_name -> arg_index
        for i, arg in enumerate(pre_args):
            if isinstance(arg, ArgPattern) and arg.expr is not None:
                name = self._get_param_name(arg.expr)
                if name:
                    pre_params[name] = i

        # 查找 post 中与 pre 共享的参数
        shared: List[Tuple[int, int, str]] = []
        for i, arg in enumerate(post_args):
            if isinstance(arg, ArgPattern) and arg.expr is not None:
                name = self._get_param_name(arg.expr)
                if name and name in pre_params:
                    shared.append((pre_params[name], i, name))

        return shared

    def _get_param_name(self, expr: Expr) -> Optional[str]:
        """从表达式中提取参数名 (如 $wq -> "wq", wq -> "wq")"""
        if isinstance(expr, NameExpr):
            name = expr.name
            if name.startswith("$"):
                return name[1:]
            return name
        if isinstance(expr, PlaceholderExpr):
            return expr.name  # 已经是去掉 $ 的
        return None

    def _ordering_params_may_alias(
        self,
        pre_inst: EventInstance,
        post_inst: EventInstance,
        shared_params: List[Tuple[int, int, str]]
    ) -> bool:
        """
        检查 pre 和 post 实例的共享参数是否可能指向同一对象。

        使用多层过滤策略:
        1. 同文件优先 (不同文件的 waitqueue 通常不相关)
        2. 参数表达式字符串匹配
        3. 结构相似性检查 (如 &xxx->field vs &yyy->field)
        """
        for pre_idx, post_idx, param_name in shared_params:
            pre_val = pre_inst.binding.get(f"arg[{pre_idx}]", "")
            post_val = post_inst.binding.get(f"arg[{post_idx}]", "")

            if not pre_val or not post_val:
                # 无法获取参数值，保守地认为可能相关
                continue

            # 检查是否可能别名
            if not self._values_may_alias(pre_val, post_val, pre_inst.file, post_inst.file):
                return False

        return True

    def _values_may_alias(self, val1: str, val2: str, file1: str, file2: str) -> bool:
        """
        检查两个表达式值是否可能指向同一对象。

        策略 (从严格到宽松):
        1. 完全相同 -> 肯定相关
        2. 规范化后相同 -> 可能相关
        3. 不同文件 + 不同结构 -> 不相关
        4. 同文件 + 相似结构 -> 可能相关
        """
        # 规范化表达式
        norm1 = self._normalize_expr_for_alias(val1)
        norm2 = self._normalize_expr_for_alias(val2)

        # 1. 完全相同
        if norm1 == norm2:
            return True

        # 2. 提取字段访问的最终字段名 (如 &dlci->gsm->event -> event)
        field1 = self._extract_final_field(norm1)
        field2 = self._extract_final_field(norm2)

        # 3. 不同文件且字段名不同 -> 不相关
        if file1 != file2:
            if field1 and field2 and field1 != field2:
                return False
            # 不同文件，即使字段名相同也大概率不是同一对象
            # 但为了保守，如果字段名相同还是允许
            if field1 != field2:
                return False

        # 4. 同文件，检查结构相似性
        # 如果字段名相同，认为可能相关
        if field1 and field2 and field1 == field2:
            return True

        # 5. 默认: 同文件认为可能相关，不同文件认为不相关
        return file1 == file2

    def _normalize_expr_for_alias(self, expr: str) -> str:
        """规范化表达式用于别名检查"""
        # 去除 & 和空格
        expr = expr.strip()
        if expr.startswith("&"):
            expr = expr[1:]
        # 去除多余空格
        expr = re.sub(r"\s+", "", expr)
        return expr

    def _extract_final_field(self, expr: str) -> Optional[str]:
        """
        提取表达式的最终字段名。
        如: dlci->gsm->event -> event
            priv->waitqueue -> waitqueue
            &port->delta_msr_wait -> delta_msr_wait
        """
        # 匹配 -> 或 . 后的最后一个标识符
        match = re.search(r"(?:->|\.)\s*([A-Za-z_]\w*)$", expr)
        if match:
            return match.group(1)
        return None

    def _resolve_target_nodes(self, prim: Primitive, inst: EventInstance, work_table: WorkTable) -> List[Node]:
        if not isinstance(prim.target, BoundarySelector):
            return []
        if prim.target.kind == "entry":
            return self._resolve_boundary_nodes(prim, inst, work_table, is_entry=True, use_target=True)
        return self._resolve_boundary_nodes(prim, inst, work_table, is_entry=False, use_target=True)

    def _resolve_source_nodes(self, prim: Primitive, inst: EventInstance, work_table: WorkTable) -> List[Node]:
        if not isinstance(prim.source, BoundarySelector):
            return []
        if prim.source.kind == "entry":
            return self._resolve_boundary_nodes(prim, inst, work_table, is_entry=True, use_target=False)
        return self._resolve_boundary_nodes(prim, inst, work_table, is_entry=False, use_target=False)

    def _resolve_boundary_nodes(
        self,
        prim: Primitive,
        inst: EventInstance,
        work_table: WorkTable,
        is_entry: bool,
        use_target: bool = True,
    ) -> List[Node]:
        """
        解析 boundary selector 对应的节点。

        Args:
            prim: Primitive 定义
            inst: 触发事件实例
            work_table: WorkTable 用于解析 handler
            is_entry: True 表示 entry，False 表示 exit
            use_target: True 使用 prim.target，False 使用 prim.source
        """
        # 根据调用来源选择正确的 selector
        selector = prim.target if use_target else prim.source
        if not isinstance(selector, BoundarySelector):
            return []

        expr = selector.expr
        fn_name = self._expr_to_func_name(expr, prim, inst, work_table)
        if not fn_name:
            return []
        if is_entry:
            fn = self._func_by_name(fn_name)
            return [fn] if fn else []
        return self._return_nodes(fn_name)

    def _expr_to_func_name(self, expr: Expr, prim: Primitive, inst: EventInstance, work_table: WorkTable) -> Optional[str]:
        if isinstance(expr, NameExpr):
            return _strip_expr_quotes(expr.name)
        if isinstance(expr, ArgExpr):
            return inst.binding.get(f"arg[{expr.index}]")
        if isinstance(expr, MemberExpr) and prim.data_flow is not None:
            work_expr = self._resolve_data_flow_expr(prim, inst)
            if not work_expr:
                return None
            handler = work_table.resolve_handler(work_expr)
            return handler
        return None

    def _resolve_data_flow_expr(self, prim: Primitive, inst: EventInstance) -> Optional[str]:
        df = prim.data_flow
        if df is None or not isinstance(prim.trigger, CallSelector):
            return None
        if isinstance(df, ArgExpr):
            idx = df.index
            raw = inst.binding.get(f"arg[{idx}]")
            if raw:
                return raw
        if isinstance(df, NameExpr):
            if df.name in inst.binding:
                return inst.binding[df.name]
            # map by argument name in trigger signature
            for i, arg_pat in enumerate(prim.trigger.args or []):
                if not isinstance(arg_pat, ArgPattern) or arg_pat.expr is None:
                    continue
                name = self._expr_to_binding_name(arg_pat.expr)
                if name == df.name:
                    return inst.binding.get(name)
        return None

    def _expr_to_binding_name(self, expr: Expr) -> str:
        """
        将表达式转换为绑定名称。

        支持：
        - NameExpr: 直接返回名称
        - PlaceholderExpr: 返回占位符名称（不带 $）
        - ArgExpr: 返回 arg[index] 格式
        - MemberExpr: 返回 base->field 或 base.field 格式
        """
        if isinstance(expr, NameExpr):
            return expr.name
        if isinstance(expr, PlaceholderExpr):
            return expr.name
        if isinstance(expr, ArgExpr):
            return f"arg[{expr.index}]"
        if isinstance(expr, MemberExpr):
            return f"{expr.base}{expr.op}{expr.field}"
        return ""

    def _func_by_name(self, name: str) -> Optional[Node]:
        if not self._func_name_to_def:
            # 首先尝试 get_function_nodes()
            for fn in self.cpg.get_function_nodes():
                fn_name = (fn.properties or {}).get("name")
                if fn_name:
                    self._func_name_to_def[str(fn_name)] = fn
            # 如果没有找到，扫描所有节点查找函数定义
            # C2Graph 生成的函数定义节点可能有 functionDefName 属性
            if not self._func_name_to_def:
                for n in self.cpg.get_all_nodes():
                    props = n.properties or {}
                    fn_name = props.get("functionDefName")
                    if fn_name:
                        self._func_name_to_def[str(fn_name)] = n
                        continue
                    sig = n.get_signature() or ""
                    if "(" not in sig:
                        continue
                    candidate = sig[: sig.find("(")].strip()
                    if candidate and _signature_looks_like_function_entry(sig, candidate):
                        self._func_name_to_def.setdefault(candidate, n)
        return self._func_name_to_def.get(name)

    def _return_nodes(self, name: str) -> List[Node]:
        if name in self._return_nodes_by_func:
            return self._return_nodes_by_func[name]
        nodes: List[Node] = []
        for n in self.cpg.get_all_nodes():
            if "Return" not in (n.stmt_type or ""):
                continue
            if (n.properties or {}).get("functionName") != name:
                continue
            nodes.append(n)
        self._return_nodes_by_func[name] = nodes
        return nodes


class V4PatternChecker:
    def __init__(self, cpg: CPG, spec: Spec, source_paths: Optional[List[str]] = None):
        self.cpg = cpg
        self.spec = spec
        self.matcher = V4EventMatcher(cpg)
        self._source_paths = [os.path.abspath(p) for p in (source_paths or [])]
        self._ident_re = re.compile(r"\b[A-Za-z_]\w*\b")
        self._assign_re = re.compile(r"(?<![=!<>])=(?![=])")
        self._kw = {
            "if", "else", "for", "while", "do", "switch", "case", "default",
            "break", "continue", "return", "sizeof", "struct", "union", "enum",
            "typedef", "static", "extern", "const", "volatile", "unsigned",
            "signed", "int", "long", "short", "char", "float", "double", "void",
            "NULL", "true", "false",
        }
        self._file_func_defs = self._collect_file_function_defs()
        self._global_symbols = self._collect_global_symbols()
        self._member_symbols = self._collect_member_symbols()
        self._func_params = self._collect_function_params()
        self._func_param_aliases = self._collect_param_aliases()
        self._func_entry_cache: Dict[str, List[Node]] = {}
        self._must_order_cache: Dict[Tuple[str, str], bool] = {}
        self._event_node_map_cache: Dict[int, Dict[str, str]] = {}
        self._guarded_by_cache: Dict[Tuple[str, str], Tuple[bool, Optional[List[str]]]] = {}
        self._predicate_engine: Optional[V4PredicateEngine] = None
        # Per-pattern lock-aware fast path context (LDG-based early pruning).
        self._pattern_lock_fastpath: Optional[Dict[str, object]] = None
        # Cached for is_concurrent fast pre-filter.
        self._spawn_targets_cache: Optional[Set[str]] = None

    def run(self) -> List[BugReport]:
        bugs: List[BugReport] = []
        topo_map = {t.name: t for t in self.spec.topologies}
        total_start = time.time()

        for pattern_idx, pattern in enumerate(self.spec.patterns, start=1):
            pattern_start = time.time()

            if pattern.use_topology:
                topo = topo_map.get(pattern.use_topology)
                if topo:
                    V4TopologyApplier(self.cpg).apply(topo)
                else:
                    print(f"[Warning] Pattern '{pattern.name}' references undefined topology '{pattern.use_topology}'")

            # Topology application may change ACPG relations per pattern.
            # Reset relation caches to avoid reusing stale results across patterns.
            self._predicate_engine = None
            self._spawn_targets_cache = None
            self._must_order_cache.clear()
            self._event_node_map_cache.clear()
            self._guarded_by_cache.clear()
            self._pattern_lock_fastpath = None

            events = self._build_event_index(pattern.events)
            self._pattern_lock_fastpath = self._build_lock_fastpath_context(pattern, events)
            if not pattern.check:
                continue
            preds = pattern.check.predicates or []
            if not preds:
                continue

            pattern_bugs: List[BugReport] = []
            pair_count = 0
            if len(preds) >= 1 and preds[0].left and preds[0].right:
                pair_count = len(events.get(preds[0].left, [])) * len(events.get(preds[0].right, []))
            event_counts = {k: len(v) for k, v in events.items()}
            primary_name = preds[0].name if preds else "unknown"
            print(
                f"[PatternStart] ({pattern_idx}/{len(self.spec.patterns)}) {pattern.name}: "
                f"primary={primary_name}, pairs={pair_count}, events={event_counts}"
            )
            # 检查是否是死锁检测 pattern，使用 LDG 优化
            if self._is_lock_order_pattern(pattern, preds):
                pattern_bugs = self._eval_lock_order_pattern_optimized(pattern, preds, events)
            elif len(preds) == 1 and preds[0].name == "not_between" and preds[0].third:
                pattern_bugs = self._eval_predicates_conjunctive(pattern, preds, events)
            elif len(preds) == 1:
                pattern_bugs = self._eval_predicate(pattern, preds[0], events)
            else:
                pattern_bugs = self._eval_predicates_conjunctive(pattern, preds, events)

            pattern_elapsed = time.time() - pattern_start
            print(
                f"[Pattern] {pattern.name}: {len(pattern_bugs)} findings, "
                f"{pattern_elapsed:.2f}s, pairs={pair_count}, events={event_counts}"
            )

            bugs.extend(pattern_bugs)

        total_elapsed = time.time() - total_start
        print(f"[Summary] Total: {len(bugs)} findings in {total_elapsed:.2f}s across {len(self.spec.patterns)} patterns")
        return bugs

    def _eval_predicates_conjunctive(
        self,
        pattern: Pattern,
        preds: List[PredicateCall],
        events: Dict[str, List[EventInstance]],
    ) -> List[BugReport]:
        """
        合取语义求值：check { p1 p2 ... } 必须全部满足才报告。
        """
        g = ACPG(self.cpg)
        out: List[BugReport] = []
        seen: Set[Tuple[Tuple[str, str], ...]] = set()

        primary = preds[0]

        def _pair_binding_ok(a: EventInstance, b: EventInstance) -> bool:
            if not self._bindings_compatible(a.user_binding, b.user_binding):
                return False
            if not self._bindings_allowed(a, b):
                return False
            return True

        def _assignment_compatible(
            assignment: Dict[str, EventInstance],
            new_name: str,
            new_inst: EventInstance,
        ) -> bool:
            for name, inst in assignment.items():
                if name == new_name:
                    continue
                if not _pair_binding_ok(new_inst, inst):
                    return False
            return True

        def _check_predicate(pred: PredicateCall, a_node: Node, b_node: Node, c_nodes: List[Node] = None):
            # 三元 bracketed_by 在递归主循环里按 EventInstance 处理，
            # 这样才能保留 $dev 这类对象绑定。
            if pred.name == "bracketed_by" and pred.third and c_nodes is not None:
                return False, None, {}

            if pred.name == "happens_before" and self._must_order(b_node, a_node):
                return False, None, {}
            if pred.name == "happens_after" and self._must_order(a_node, b_node):
                return False, None, {}
            satisfied, path, info = self._check_relation(g, pred.name, a_node, b_node)
            if pred.negated:
                satisfied = not satisfied
                path = None
            return satisfied, path, info

        def _check_not_between(
            start_inst: EventInstance,
            middle_insts: List[EventInstance],
            end_inst: EventInstance,
        ) -> Tuple[bool, Dict[str, object]]:
            start = self.cpg.find_node(start_inst.node_id)
            end = self.cpg.find_node(end_inst.node_id)
            if not start or not end:
                return False, {}

            start_file, start_line, _ = _node_loc(start)
            end_file, end_line, _ = _node_loc(end)
            start_fn = self._node_function(start)
            end_fn = self._node_function(end)
            info: Dict[str, object] = {
                "start_file": start_file,
                "end_file": end_file,
                "start_function": start_fn,
                "end_function": end_fn,
                "start_line": start_line,
                "end_line": end_line,
                "middle_event": "",
            }
            if not (
                start_file
                and start_file == end_file
                and start_fn
                and start_fn == end_fn
                and start_line > 0
                and end_line > 0
                and start_line < end_line
            ):
                return False, info

            for mid_inst in middle_insts:
                if not _pair_binding_ok(start_inst, mid_inst):
                    continue
                if not _pair_binding_ok(end_inst, mid_inst):
                    continue
                mid = self.cpg.find_node(mid_inst.node_id)
                if not mid:
                    continue
                mid_file, mid_line, _ = _node_loc(mid)
                mid_fn = self._node_function(mid)
                if (
                    mid_file == start_file
                    and mid_fn == start_fn
                    and start_line < mid_line < end_line
                ):
                    info.update(
                        {
                            "middle_node_id": mid_inst.node_id,
                            "middle_file": mid_file,
                            "middle_function": mid_fn,
                            "middle_line": mid_line,
                        }
                    )
                    return False, info

            return True, info

        def _recurse(
            idx: int,
            assignment: Dict[str, EventInstance],
            pred_evidence: List[Dict[str, object]],
        ):
            if idx >= len(preds):
                merged_binding: Dict[str, str] = {}
                for inst in assignment.values():
                    merged_binding.update(inst.user_binding or {})
                if pattern.check and pattern.check.constraints:
                    if not self._check_binding_constraints(pattern.check.constraints, merged_binding):
                        return

                assign_key = tuple(sorted((k, v.node_id) for k, v in assignment.items()))
                if assign_key in seen:
                    return
                seen.add(assign_key)

                src_inst = assignment.get(primary.left)
                sink_inst = assignment.get(primary.right)
                if not sink_inst and primary.third:
                    sink_inst = assignment.get(primary.third)
                if not src_inst or not sink_inst:
                    return
                a_node = self.cpg.find_node(src_inst.node_id)
                b_node = self.cpg.find_node(sink_inst.node_id)
                if not a_node or not b_node:
                    return

                sf, sl, sfn = _node_loc(a_node)
                cf, cl, cfn = _node_loc(b_node)
                sfn = sfn or self._node_function(a_node)
                cfn = cfn or self._node_function(b_node)
                guard_info = self._evaluate_guard_constraints(pattern.guards, events, a_node, b_node)

                primary_path = pred_evidence[0].get("path", []) if pred_evidence else []
                primary_info = pred_evidence[0].get("path_info", {}) if pred_evidence else {}
                out.append(
                    BugReport(
                        kind="V4PatternViolation",
                        pattern=pattern.name,
                        predicate=primary.name,
                        source_node_id=src_inst.node_id,
                        sink_node_id=sink_inst.node_id,
                        path_node_ids=primary_path or [],
                        message=f"conjunctive check 触发: {sf}:{sl} -> {cf}:{cl} ({len(preds)} predicates)",
                        extra={
                            "source": {"file": sf, "line": sl, "function": sfn},
                            "sink": {"file": cf, "line": cl, "function": cfn},
                            "guards": guard_info,
                            "path_info": primary_info or {},
                            "conjunctive": True,
                            "predicate_evidence": pred_evidence,
                        },
                    )
                )
                return

            pred = preds[idx]
            lhs = events.get(pred.left, [])
            rhs = events.get(pred.right, [])
            if pred.name == "not_between" and pred.third:
                third = events.get(pred.third, [])
                if not lhs or not third:
                    return
            elif not lhs or not rhs:
                return

            # 处理三元谓词 bracketed_by(action, lock_event, unlock_event)
            if pred.name == "bracketed_by" and pred.third:
                third_insts = events.get(pred.third, [])
                if not third_insts:
                    return
                lhs_fixed = assignment.get(pred.left)
                lhs_candidates = [lhs_fixed] if lhs_fixed else lhs

                for a_inst in lhs_candidates:
                    if a_inst is None:
                        continue
                    if pred.left not in assignment and not _assignment_compatible(assignment, pred.left, a_inst):
                        continue

                    # 检查 action 是否被 lock/unlock 包围
                    satisfied, matched_lock, matched_unlock, path = self._check_bracketed_by(
                        a_inst, rhs, third_insts, pattern.check.constraints if pattern.check else []
                    )
                    if pred.negated:
                        satisfied = not satisfied
                        path = None

                    if not satisfied:
                        continue

                    new_assign = dict(assignment)
                    new_assign[pred.left] = a_inst
                    # 不需要为 lock/unlock 分配具体实例，因为我们已经找到了配对

                    ev = {
                        "name": pred.name,
                        "negated": pred.negated,
                        "left_event": pred.left,
                        "right_event": pred.right,
                        "third_event": pred.third,
                        "left_node_id": a_inst.node_id,
                        "matched_lock_id": matched_lock.id if matched_lock else None,
                        "matched_unlock_id": matched_unlock.id if matched_unlock else None,
                        "path": path or [],
                        "path_info": {},
                    }
                    _recurse(idx + 1, new_assign, pred_evidence + [ev])
                return

            if pred.name == "not_between" and pred.third:
                middle_all = events.get(pred.right, [])
                third = events.get(pred.third, [])
                if not third:
                    return

                lhs_fixed = assignment.get(pred.left)
                middle_fixed = assignment.get(pred.right)
                third_fixed = assignment.get(pred.third)
                lhs_candidates = [lhs_fixed] if lhs_fixed else lhs
                middle_candidates = [middle_fixed] if middle_fixed else middle_all
                third_candidates = [third_fixed] if third_fixed else third

                for a_inst in lhs_candidates:
                    if a_inst is None:
                        continue
                    if pred.left not in assignment and not _assignment_compatible(assignment, pred.left, a_inst):
                        continue
                    for c_inst in third_candidates:
                        if c_inst is None:
                            continue
                        if not _pair_binding_ok(a_inst, c_inst):
                            continue
                        if pred.third not in assignment and not _assignment_compatible(assignment, pred.third, c_inst):
                            continue

                        satisfied, path_info = _check_not_between(a_inst, middle_candidates, c_inst)
                        if pred.negated:
                            satisfied = not satisfied
                        if not satisfied:
                            continue

                        new_assign = dict(assignment)
                        new_assign[pred.left] = a_inst
                        new_assign[pred.third] = c_inst

                        ev = {
                            "name": pred.name,
                            "negated": pred.negated,
                            "left_event": pred.left,
                            "right_event": pred.right,
                            "third_event": pred.third,
                            "left_node_id": a_inst.node_id,
                            "right_node_id": None,
                            "third_node_id": c_inst.node_id,
                            "path": [],
                            "path_info": path_info or {},
                        }
                        _recurse(idx + 1, new_assign, pred_evidence + [ev])
                return

            lhs_fixed = assignment.get(pred.left)
            rhs_fixed = assignment.get(pred.right)
            lhs_candidates = [lhs_fixed] if lhs_fixed else lhs
            rhs_candidates = [rhs_fixed] if rhs_fixed else rhs

            for a_inst in lhs_candidates:
                if a_inst is None:
                    continue
                if pred.left not in assignment and not _assignment_compatible(assignment, pred.left, a_inst):
                    continue
                for b_inst in rhs_candidates:
                    if b_inst is None:
                        continue
                    if not _pair_binding_ok(a_inst, b_inst):
                        continue
                    if self._should_reject_lock_fastpath(pred, a_inst, b_inst):
                        continue
                    if self._should_reject_concurrency_fastpath(pred, a_inst, b_inst):
                        continue
                    if pred.right not in assignment and not _assignment_compatible(assignment, pred.right, b_inst):
                        continue

                    a_node = self.cpg.find_node(a_inst.node_id)
                    b_node = self.cpg.find_node(b_inst.node_id)
                    if not a_node or not b_node:
                        continue

                    satisfied, path, path_info = _check_predicate(pred, a_node, b_node)
                    if not satisfied:
                        continue

                    new_assign = dict(assignment)
                    new_assign[pred.left] = a_inst
                    new_assign[pred.right] = b_inst

                    ev = {
                        "name": pred.name,
                        "negated": pred.negated,
                        "left_event": pred.left,
                        "right_event": pred.right,
                        "left_node_id": a_inst.node_id,
                        "right_node_id": b_inst.node_id,
                        "path": path or [],
                        "path_info": path_info or {},
                    }
                    _recurse(idx + 1, new_assign, pred_evidence + [ev])

        _recurse(0, {}, [])
        return out

    def _build_event_index(self, events: List[EventDecl]) -> Dict[str, List[EventInstance]]:
        out: Dict[str, List[EventInstance]] = {}
        for ev in events:
            insts: List[EventInstance] = []
            for sel in ev.selectors:
                insts.extend(self.matcher.match_selector(ev.name, sel))
            out[ev.name] = insts
        return out

    def _eval_predicate(
        self,
        pattern: Pattern,
        pred: PredicateCall,
        events: Dict[str, List[EventInstance]],
    ) -> List[BugReport]:
        lhs = events.get(pred.left, [])
        rhs = events.get(pred.right, [])
        if not lhs or not rhs:
            return []

        g = ACPG(self.cpg)
        out: List[BugReport] = []

        # 特殊处理三元谓词 bracketed_by
        if pred.name == "bracketed_by" and pred.third:
            return self._eval_bracketed_by_predicate(pattern, pred, events)

        seen: Set[Tuple[str, str, Tuple[Tuple[str, str], ...]]] = set()
        candidate_pairs = self._precompute_concurrent_pairs(pred, lhs, rhs)
        for a, b in candidate_pairs:
            a_node = self.cpg.find_node(a.node_id)
            if not a_node:
                continue
            # 使用 user_binding 进行兼容性检查，避免 arg[N] 形式的自动绑定干扰
            if not self._bindings_compatible(a.user_binding, b.user_binding):
                continue
            if not self._bindings_allowed(a, b):
                continue
            # 检查 binding 约束 (如 not_equal($lock1, $lock2))
            if pattern.check and pattern.check.constraints:
                merged_binding = {**a.user_binding, **b.user_binding}
                if not self._check_binding_constraints(pattern.check.constraints, merged_binding):
                    continue
            if self._should_reject_lock_fastpath(pred, a, b):
                continue
            if self._should_reject_concurrency_fastpath(pred, a, b):
                continue
            b_node = self.cpg.find_node(b.node_id)
            if not b_node:
                continue
            if pred.name == "happens_before" and self._must_order(b_node, a_node):
                continue
            if pred.name == "happens_after" and self._must_order(a_node, b_node):
                continue

            satisfied, path, path_info = self._check_relation(g, pred.name, a_node, b_node)
            if pred.negated:
                satisfied = not satisfied
                path = None
            if not satisfied:
                continue

            shared = tuple(sorted((k, a.binding[k]) for k in (set(a.binding) & set(b.binding)) if a.binding.get(k) == b.binding.get(k)))
            dedupe_key = (a.node_id, b.node_id, shared)
            if dedupe_key in seen:
                continue
            seen.add(dedupe_key)

            sf, sl, sfn = _node_loc(a_node)
            cf, cl, cfn = _node_loc(b_node)
            sfn = sfn or self._node_function(a_node)
            cfn = cfn or self._node_function(b_node)
            guard_info = self._evaluate_guard_constraints(pattern.guards, events, a_node, b_node)
            out.append(
                BugReport(
                    kind="V4PatternViolation",
                    pattern=pattern.name,
                    predicate=pred.name,
                    source_node_id=a.node_id,
                    sink_node_id=b.node_id,
                    path_node_ids=path or [],
                    message=f"{'not ' if pred.negated else ''}{pred.name}({pred.left}, {pred.right}) 触发: {sf}:{sl} -> {cf}:{cl}",
                    extra={
                        "source": {"file": sf, "line": sl, "function": sfn},
                        "sink": {"file": cf, "line": cl, "function": cfn},
                        "guards": guard_info,
                        "path_info": path_info or {},
                    },
                )
            )
            # Verbose path logging disabled for performance
            # Set CONCORD_VERBOSE=1 to enable detailed path output
            if os.getenv("CONCORD_VERBOSE", "0") == "1" and path_info:
                print(f"[Path] {pred.name} {pattern.name}")
                print(f"  segments: {path_info.get('segments')}")
                print(f"  constraints: {path_info.get('constraints')}")
                print("  statements:")
                for item in path_info.get("nodes", []):
                    print(f"    - {item.get('statement')}")
        return out

    def _is_lock_call_name(self, name_pattern: str) -> bool:
        """
        Heuristic check: whether a call selector likely represents a lock acquire operation.
        """
        name = (name_pattern or "").lower()
        if not name:
            return False
        # Unlock / release APIs are not lock-acquire events.
        if "unlock" in name or "release" in name:
            return False
        lock_keywords = (
            "lock",
            "down_read",
            "down_write",
            "read_lock",
            "write_lock",
            "mutex_lock",
            "spin_lock",
            "raw_spin_lock",
            "lock_sock",
            "seqlock",
            "local_lock",
            "rtnl_lock",
        )
        return any(k in name for k in lock_keywords)

    def _build_lock_fastpath_context(
        self,
        pattern: Pattern,
        events: Dict[str, List[EventInstance]],
    ) -> Optional[Dict[str, object]]:
        """
        Build per-pattern LDG context for lock-aware predicate pruning.
        This does NOT replace predicate semantics; it only rejects obviously impossible
        happens_before/happens_after lock pairs before expensive graph checks.
        """
        try:
            from concord.acpg.lock_dependency_graph import LockDependencyGraph, LockAcquisition
        except Exception:
            return None

        event_to_lock_var: Dict[str, str] = {}
        lock_event_names: Set[str] = set()
        for ev in pattern.events:
            for sel in ev.selectors:
                if not isinstance(sel, CallSelector):
                    continue
                if not self._is_lock_call_name(sel.name_pattern):
                    continue
                lock_event_names.add(ev.name)
                for arg in (sel.args or []):
                    if not isinstance(arg, ArgPattern) or not arg.expr:
                        continue
                    if isinstance(arg.expr, PlaceholderExpr):
                        v = "$" + arg.expr.name
                        if (
                            v.startswith("$lock")
                            or v.startswith("$sk")
                            or v.startswith("$sem")
                            or v.startswith("$mutex")
                            or v.startswith("$rw")
                        ):
                            event_to_lock_var[ev.name] = v
                            break

        if not lock_event_names:
            return None

        ldg = LockDependencyGraph(self.cpg)
        node_to_lock_obj: Dict[str, str] = {}
        lock_acq_count = 0
        for event_name in lock_event_names:
            for inst in events.get(event_name, []):
                lock_obj: Optional[str] = None
                bind_key = event_to_lock_var.get(event_name, "")
                if bind_key and inst.user_binding:
                    lock_obj = inst.user_binding.get(bind_key)
                if not lock_obj and inst.user_binding:
                    for k, v in inst.user_binding.items():
                        if (
                            k.startswith("$lock")
                            or k.startswith("$sk")
                            or k.startswith("$sem")
                            or k.startswith("$mutex")
                            or k.startswith("$rw")
                        ):
                            lock_obj = v
                            break
                if not lock_obj:
                    # Keep distinct when no explicit binding exists.
                    lock_obj = f"lock@{inst.node_id}"
                node_to_lock_obj[inst.node_id] = lock_obj
                ldg.add_lock_acquisition(
                    LockAcquisition(
                        node_id=inst.node_id,
                        lock_obj=lock_obj,
                        function=inst.function,
                        file=inst.file,
                        line=inst.line,
                        lock_type=event_name,
                        event_name=event_name,
                    )
                )
                lock_acq_count += 1

        if lock_acq_count < 2:
            return None

        ldg.build_dependencies_intra_function()
        dep_pairs: Set[Tuple[str, str]] = set()
        for lock_a, deps in ldg._edges.items():  # internal read for fast lookup
            for lock_b, edge_list in deps.items():
                if edge_list:
                    dep_pairs.add((lock_a, lock_b))

        stats = ldg.get_stats()
        return {
            "lock_event_names": lock_event_names,
            "event_to_lock_var": event_to_lock_var,
            "node_to_lock_obj": node_to_lock_obj,
            "dep_pairs": dep_pairs,
            "stats": stats,
        }

    def _should_reject_lock_fastpath(
        self,
        pred: PredicateCall,
        a_inst: EventInstance,
        b_inst: EventInstance,
    ) -> bool:
        """
        Early prune for lock predicates:
        - if both sides are lock events and LDG has no corresponding lock dependency,
          reject before expensive path/concurrency checks.
        """
        ctx = self._pattern_lock_fastpath
        if not ctx:
            return False
        if pred.name not in ("happens_before", "happens_after"):
            return False

        lock_event_names = ctx.get("lock_event_names", set())
        if pred.left not in lock_event_names or pred.right not in lock_event_names:
            return False

        node_to_lock_obj = ctx.get("node_to_lock_obj", {})
        dep_pairs = ctx.get("dep_pairs", set())
        lock_a = node_to_lock_obj.get(a_inst.node_id)
        lock_b = node_to_lock_obj.get(b_inst.node_id)
        if not lock_a or not lock_b:
            return False

        # Same lock object: do not prune aggressively.
        if lock_a == lock_b:
            return False

        if pred.name == "happens_before":
            return (lock_a, lock_b) not in dep_pairs
        return (lock_b, lock_a) not in dep_pairs

    def _is_concurrency_predicate(self, pred_name: str) -> bool:
        return pred_name in ("is_concurrent", "may_concurrent")

    def _get_spawn_targets_cached(self) -> Set[str]:
        if self._spawn_targets_cache is not None:
            return self._spawn_targets_cache
        if self._predicate_engine is None:
            self._predicate_engine = V4PredicateEngine(self.cpg)
        self._spawn_targets_cache = self._predicate_engine.get_spawn_targets()
        return self._spawn_targets_cache

    def _should_reject_concurrency_fastpath(
        self,
        pred: PredicateCall,
        a_inst: EventInstance,
        b_inst: EventInstance,
    ) -> bool:
        """
        Early prune for is_concurrent/may_concurrent:
        - same function => cannot be concurrent
        - both functions are not SPAWN target => cannot satisfy cross_spawn
        """
        if not self._is_concurrency_predicate(pred.name):
            return False
        a_node = self.cpg.find_node(a_inst.node_id)
        b_node = self.cpg.find_node(b_inst.node_id)
        if not a_node or not b_node:
            return False
        a_fn = self._node_function(a_node)
        b_fn = self._node_function(b_node)
        if a_fn and b_fn and a_fn == b_fn:
            return True
        if a_fn and b_fn:
            spawn_targets = self._get_spawn_targets_cached()
            if a_fn not in spawn_targets and b_fn not in spawn_targets:
                return True
        return False

    def _precompute_concurrent_pairs(
        self,
        pred: PredicateCall,
        lhs: List[EventInstance],
        rhs: List[EventInstance],
    ) -> List[Tuple[EventInstance, EventInstance]]:
        """
        Batch pre-filter for concurrency predicates.
        """
        if not self._is_concurrency_predicate(pred.name):
            return [(a, b) for a in lhs for b in rhs]

        spawn_targets = self._get_spawn_targets_cached()
        lhs_by_fn: Dict[str, List[EventInstance]] = {}
        rhs_by_fn: Dict[str, List[EventInstance]] = {}
        lhs_unknown: List[EventInstance] = []
        rhs_unknown: List[EventInstance] = []

        for inst in lhs:
            n = self.cpg.find_node(inst.node_id)
            fn = self._node_function(n) if n else ""
            if fn:
                lhs_by_fn.setdefault(fn, []).append(inst)
            else:
                lhs_unknown.append(inst)
        for inst in rhs:
            n = self.cpg.find_node(inst.node_id)
            fn = self._node_function(n) if n else ""
            if fn:
                rhs_by_fn.setdefault(fn, []).append(inst)
            else:
                rhs_unknown.append(inst)

        pairs: List[Tuple[EventInstance, EventInstance]] = []
        seen: Set[Tuple[str, str]] = set()
        for a_fn, a_insts in lhs_by_fn.items():
            for b_fn, b_insts in rhs_by_fn.items():
                if a_fn == b_fn:
                    continue
                if a_fn not in spawn_targets and b_fn not in spawn_targets:
                    continue
                for a in a_insts:
                    for b in b_insts:
                        key = (a.node_id, b.node_id)
                        if key in seen:
                            continue
                        seen.add(key)
                        pairs.append((a, b))

        # Unknown-function instances keep conservative behavior.
        for a in lhs_unknown:
            for b in rhs:
                key = (a.node_id, b.node_id)
                if key in seen:
                    continue
                seen.add(key)
                pairs.append((a, b))
        for b in rhs_unknown:
            for a in lhs:
                key = (a.node_id, b.node_id)
                if key in seen:
                    continue
                seen.add(key)
                pairs.append((a, b))
        return pairs

    def _eval_bracketed_by_predicate(
        self,
        pattern: Pattern,
        pred: PredicateCall,
        events: Dict[str, List[EventInstance]],
    ) -> List[BugReport]:
        """
        评估 bracketed_by(action, lock_event, unlock_event) 谓词。

        语义：检查 action 是否被某对 (lock, unlock) 包围保护。
        not bracketed_by(A, L, U): A 不在任何 L-U 配对的括号内 -> 报告 bug
        """
        action_insts = events.get(pred.left, [])
        lock_insts = events.get(pred.right, [])
        unlock_insts = events.get(pred.third, [])

        if not action_insts or not lock_insts or not unlock_insts:
            return []

        out: List[BugReport] = []
        seen: Set[str] = set()

        for a_inst in action_insts:
            a_node = self.cpg.find_node(a_inst.node_id)
            if not a_node:
                continue

            if a_inst.node_id in seen:
                continue

            constraints = pattern.check.constraints if pattern.check else []
            if constraints and not self._event_group_compatible([a_inst], constraints):
                continue

            satisfied, matched_lock, matched_unlock, path = self._check_bracketed_by(
                a_inst, lock_insts, unlock_insts, constraints
            )

            # 应用 negation
            if pred.negated:
                satisfied = not satisfied
                path = None

            if not satisfied:
                continue

            seen.add(a_inst.node_id)

            sf, sl, sfn = _node_loc(a_node)
            sfn = sfn or self._node_function(a_node)
            # 对于 not bracketed_by，sink 是匹配的 lock（如果有）或第一个 lock
            if matched_lock:
                cf, cl, cfn = _node_loc(matched_lock)
                cfn = cfn or self._node_function(matched_lock)
                sink_node_id = matched_lock.id
            else:
                # 没有匹配的 lock，使用第一个 lock 作为参考
                compatible_lock = self._first_compatible_event_node(a_inst, lock_insts)
                if compatible_lock:
                    cf, cl, cfn = _node_loc(compatible_lock)
                    cfn = cfn or self._node_function(compatible_lock)
                    sink_node_id = compatible_lock.id
                else:
                    cf, cl, cfn = "", 0, ""
                    sink_node_id = ""

            guard_target = matched_lock or self._first_compatible_event_node(a_inst, lock_insts) or a_node
            guard_info = self._evaluate_guard_constraints(pattern.guards, events, a_node, guard_target)

            out.append(
                BugReport(
                    kind="V4PatternViolation",
                    pattern=pattern.name,
                    predicate=pred.name,
                    source_node_id=a_inst.node_id,
                    sink_node_id=sink_node_id,
                    path_node_ids=path or [],
                    message=f"{'not ' if pred.negated else ''}{pred.name}({pred.left}, {pred.right}) 触发: {sf}:{sl} -> {cf}:{cl}",
                    extra={
                        "source": {"file": sf, "line": sl, "function": sfn},
                        "sink": {"file": cf, "line": cl, "function": cfn},
                        "guards": guard_info,
                        "path_info": {"bracketed_by": {
                            "action": a_inst.node_id,
                            "matched_lock": matched_lock.id if matched_lock else None,
                            "matched_unlock": matched_unlock.id if matched_unlock else None,
                        }},
                    },
                )
            )

        return out

    def _evaluate_guard_constraints(
        self,
        guards: List[GuardDecl],
        events: Dict[str, List[EventInstance]],
        a_node: Node,
        b_node: Node,
    ) -> List[Dict[str, object]]:
        if not guards:
            return []
        out: List[Dict[str, object]] = []
        events_key = id(events)
        node_to_event = self._event_node_map_cache.get(events_key)
        if node_to_event is None:
            node_to_event = {}
            for ev_name, insts in events.items():
                for inst in insts:
                    node_to_event[inst.node_id] = ev_name
            self._event_node_map_cache[events_key] = node_to_event

        for gd in guards:
            action_nodes: List[Node] = []
            if node_to_event.get(a_node.id) == gd.action_event:
                action_nodes.append(a_node)
            if node_to_event.get(b_node.id) == gd.action_event and b_node.id != a_node.id:
                action_nodes.append(b_node)
            if not action_nodes:
                continue
            guard_insts = events.get(gd.guard_event, [])
            guard_nodes = [self.cpg.find_node(i.node_id) for i in guard_insts]
            guard_nodes = [n for n in guard_nodes if n is not None]

            for action_node in action_nodes:
                satisfied = False
                guard_hit = None
                guard_path = None

                # 关键修复：如果 source 节点 (a_node) 就是 guard 事件，
                # 且 happens_before 路径已经证明 guard 在 action 之前，
                # 则直接标记为 satisfied
                if node_to_event.get(a_node.id) == gd.guard_event:
                    # source 本身就是 guard，路径已证明 guard -> action 顺序
                    satisfied = True
                    guard_hit = a_node.id
                    guard_path = [a_node.id, action_node.id]
                else:
                    # 原有逻辑：检查是否有其他 guard 节点保护 action
                    for gnode in guard_nodes:
                        cache_key = (action_node.id, gnode.id)
                        cached = self._guarded_by_cache.get(cache_key)
                        if cached is None:
                            cached = self._check_guarded_by(action_node, gnode)
                            self._guarded_by_cache[cache_key] = cached
                        ok, path = cached
                        if ok:
                            satisfied = True
                            guard_hit = gnode.id
                            guard_path = path
                            break
                out.append(
                    {
                        "guard": gd.name,
                        "action_event": gd.action_event,
                        "guard_event": gd.guard_event,
                        "action_node_id": action_node.id,
                        "guard_node_id": guard_hit,
                        "satisfied": satisfied,
                        "path_node_ids": guard_path or [],
                        "object": self._expr_to_text(gd.object_expr) if gd.object_expr else "",
                    }
                )
        return out

    def _check_relation(
        self,
        g: ACPG,
        name: str,
        a: Node,
        b: Node,
    ) -> Tuple[bool, Optional[List[str]], Dict[str, object]]:
        """
        谓词求值。

        使用 V4PredicateEngine 进行谓词语义判断。

        谓词语义：
        - may_reach(A, B): A 到 B 存在路径
        - happens_before(A, B): 同 may_reach(A, B)
        - happens_after(A, B): 同 may_reach(B, A)
        - ordered(A, B): may_reach(A, B) OR may_reach(B, A)
        - unordered(A, B): NOT ordered(A, B)
        - cross_spawn(A, B): A/B 跨越 SPAWN 边
        - is_concurrent/may_concurrent(A, B): unordered + cross_spawn + not joined
        - lexically_before(A, B): same source function and A's line is before B
        - guarded_by(A, B): 特殊语义，检查 A 是否被 B 保护
        """
        # 特殊谓词：guarded_by
        if name == "guarded_by":
            ok, path = self._check_guarded_by(a, b)
            return ok, path, {}

        if name == "lexically_before":
            af, al, _ = _node_loc(a)
            bf, bl, _ = _node_loc(b)
            a_fn = self._node_function(a)
            b_fn = self._node_function(b)
            satisfied = bool(af and af == bf and a_fn and a_fn == b_fn and al > 0 and bl > 0 and al < bl)
            return satisfied, None, {
                "a_file": af,
                "b_file": bf,
                "a_function": a_fn,
                "b_function": b_fn,
                "a_line": al,
                "b_line": bl,
            }

        # 使用谓词引擎（懒初始化）
        if not hasattr(self, '_predicate_engine') or self._predicate_engine is None:
            self._predicate_engine = V4PredicateEngine(self.cpg)
        engine = self._predicate_engine

        edge_types = (EdgeType.CFG, EdgeType.CG, EdgeType.SPAWN, EdgeType.SYNC_BARRIER)

        if name == "may_reach":
            result = engine.may_reach(a, b)
            path = result.path
            info = self._build_path_info(path, [{"direction": "forward", "node_ids": path}]) if path else {}
            return result.satisfied, path, info

        if name == "happens_before":
            # 语义：may_reach(A, B) - A 可能先于 B 执行
            # 同时尝试 spawn bridge 路径
            path, info = self._candidate_path(g, a, b, edge_types=edge_types)
            return (path is not None), path, info

        if name == "happens_after":
            # 语义：may_reach(B, A) - B 可能先于 A 执行
            path, info = self._candidate_path(g, b, a, edge_types=edge_types)
            return (path is not None), path, info

        if name == "ordered":
            result = engine.ordered(a, b)
            path = result.path
            info = self._build_path_info(path, [{"direction": "forward", "node_ids": path}]) if path else {}
            info["predicate_info"] = result.info
            return result.satisfied, path, info

        if name == "unordered":
            result = engine.unordered(a, b)
            return result.satisfied, None, result.info or {}

        if name == "cross_spawn":
            result = engine.cross_spawn(a, b)
            return result.satisfied, None, result.info or {}

        if name == "same_context":
            result = engine.same_context(a, b)
            return result.satisfied, None, result.info or {}

        if name == "joined":
            result = engine.joined(a, b)
            return result.satisfied, None, result.info or {}

        if name in ("is_concurrent", "may_concurrent"):
            # 新语义：unordered + cross_spawn + not joined
            result = engine.may_concurrent(a, b)
            info = result.info or {}
            # 添加详细信息供调试
            info["predicate"] = name
            info["a_node"] = a.id
            info["b_node"] = b.id
            return result.satisfied, None, info

        if name == "same_function":
            # 检查两个节点是否在同一函数内
            a_fn = self._node_function(a)
            b_fn = self._node_function(b)
            satisfied = bool(a_fn and a_fn == b_fn)
            return satisfied, None, {"a_function": a_fn, "b_function": b_fn}

        return (False, None, {"error": f"unknown predicate: {name}"})

    def _is_lock_order_pattern(self, pattern: Pattern, preds: List[PredicateCall]) -> bool:
        """
        检查是否是锁顺序检测 pattern（可以使用 LDG 优化）

        特征：
        1. 谓词包含：happens_before(A, B), happens_before(C, D), is_concurrent(A, C)
        2. 有 not_same_obj 约束
        3. 至少 2 个 happens_before 谓词

        从 DSL pattern 中提取锁事件定义，而不是硬编码。
        """
        if len(preds) < 3:
            return False

        pred_names = {p.name for p in preds}

        # 必须包含这些谓词
        required = {"happens_before", "is_concurrent"}
        if not required.issubset(pred_names):
            return False

        # 检查谓词结构：至少 2 个 happens_before
        hb_count = sum(1 for p in preds if p.name == "happens_before")
        if hb_count < 2:
            return False

        return True

    def _extract_lock_order_structure(
        self,
        pattern: Pattern,
        preds: List[PredicateCall],
    ) -> Optional[Dict[str, object]]:
        """
        从 DSL pattern 中提取锁顺序检测的结构信息

        返回：
        {
            "lock_pairs": [
                {"first_event": "Lock1First", "second_event": "Lock2Second", "lock_var": "$lock1"},
                {"first_event": "Lock2First", "second_event": "Lock1Second", "lock_var": "$lock2"},
            ],
            "concurrent_events": [("Lock1First", "Lock2First")],
            "not_same_obj_vars": [("$lock1", "$lock2")],
        }
        """
        # 提取 happens_before 谓词对
        hb_pairs = []
        for p in preds:
            if p.name == "happens_before":
                hb_pairs.append((p.left, p.right))

        if len(hb_pairs) < 2:
            return None

        # 提取 is_concurrent 谓词对
        concurrent_pairs = []
        for p in preds:
            if p.name in ("is_concurrent", "may_concurrent"):
                concurrent_pairs.append((p.left, p.right))

        # 提取 not_same_obj 约束
        not_same_obj_vars = []
        if pattern.check and pattern.check.constraints:
            for c in pattern.check.constraints:
                if c.kind == "not_same_obj":
                    left_var = self._expr_to_binding_name(c.left)
                    right_var = self._expr_to_binding_name(c.right)
                    if left_var and right_var:
                        not_same_obj_vars.append((left_var, right_var))

        # 从事件定义中提取锁变量绑定
        event_to_lock_var: Dict[str, str] = {}
        for ev in pattern.events:
            for sel in ev.selectors:
                if isinstance(sel, CallSelector):
                    # 检查参数中的绑定变量
                    for arg in (sel.args or []):
                        if isinstance(arg, ArgPattern) and arg.expr:
                            # 检查是否是 PlaceholderExpr（绑定变量）
                            if isinstance(arg.expr, PlaceholderExpr):
                                var_name = "$" + arg.expr.name
                                if var_name.startswith("$lock") or var_name.startswith("$sk") or var_name.startswith("$mutex"):
                                    event_to_lock_var[ev.name] = var_name
                                    break

        # 构建锁对信息
        lock_pairs = []
        for first_ev, second_ev in hb_pairs:
            lock_var = event_to_lock_var.get(first_ev) or event_to_lock_var.get(second_ev)
            lock_pairs.append({
                "first_event": first_ev,
                "second_event": second_ev,
                "lock_var": lock_var,
            })

        return {
            "lock_pairs": lock_pairs,
            "concurrent_events": concurrent_pairs,
            "not_same_obj_vars": not_same_obj_vars,
            "event_to_lock_var": event_to_lock_var,
        }

    def _eval_lock_order_pattern_optimized(
        self,
        pattern: Pattern,
        preds: List[PredicateCall],
        events: Dict[str, List[EventInstance]],
    ) -> List[BugReport]:
        """
        使用 Lock Dependency Graph 优化的死锁检测

        算法：
        1. 从 DSL pattern 中提取锁事件定义
        2. 构建锁依赖图（一次性）
        3. 在 LDG 上检测环
        4. 对环进行并发性验证

        复杂度：O(V + E) 而非 O(n⁴)
        """
        from concord.acpg.lock_dependency_graph import LockDependencyGraph, LockAcquisition, DeadlockCandidate

        print(f"  [LDG] Using Lock Dependency Graph optimization for {pattern.name}")
        ldg_start = time.time()

        # 1. 从 DSL pattern 中提取锁顺序结构
        structure = self._extract_lock_order_structure(pattern, preds)
        if not structure:
            print(f"  [LDG] Failed to extract lock order structure, falling back to default")
            return self._eval_predicates_conjunctive(pattern, preds, events)

        lock_pairs = structure["lock_pairs"]
        concurrent_events = structure["concurrent_events"]
        not_same_obj_vars = structure["not_same_obj_vars"]
        event_to_lock_var = structure["event_to_lock_var"]

        print(f"  [LDG] Extracted structure: {len(lock_pairs)} lock pairs, {len(concurrent_events)} concurrent checks")
        print(f"  [LDG] Event to lock var mapping: {event_to_lock_var}")

        # 2. 收集所有锁获取事件（从 DSL 定义的事件中）
        ldg = LockDependencyGraph(self.cpg)

        # 收集所有参与锁顺序检测的事件
        relevant_events: Set[str] = set()
        for pair in lock_pairs:
            relevant_events.add(pair["first_event"])
            relevant_events.add(pair["second_event"])

        for event_name in relevant_events:
            instances = events.get(event_name, [])
            for inst in instances:
                # 从 user_binding 中提取锁对象标识
                lock_obj = None
                lock_var = event_to_lock_var.get(event_name)

                if lock_var and inst.user_binding:
                    lock_obj = inst.user_binding.get(lock_var)

                # 如果没有找到，尝试从所有绑定中查找
                if not lock_obj and inst.user_binding:
                    for key, val in inst.user_binding.items():
                        if key.startswith("$lock") or key.startswith("$sk") or key.startswith("$mutex"):
                            lock_obj = val
                            break

                if not lock_obj:
                    # 使用节点 ID 作为锁标识（最后的回退）
                    lock_obj = f"lock@{inst.node_id}"

                acq = LockAcquisition(
                    node_id=inst.node_id,
                    lock_obj=lock_obj,
                    function=inst.function,
                    file=inst.file,
                    line=inst.line,
                    lock_type=event_name,  # 记录事件类型
                )
                ldg.add_lock_acquisition(acq)

        # 3. 构建依赖关系
        ldg.build_dependencies_intra_function()

        stats = ldg.get_stats()
        print(f"  [LDG] Built graph: {stats['lock_objects']} locks, {stats['dependency_edges']} edges, {stats['lock_acquisitions']} acquisitions")

        # 4. 检测死锁环
        candidates = ldg.find_deadlock_cycles()
        print(f"  [LDG] Found {len(candidates)} potential deadlock cycles")

        # 5. 并发性验证
        g = ACPG(self.cpg)
        out: List[BugReport] = []

        for candidate in candidates:
            # 检查两条路径是否可能并发
            node_ab = self.cpg.find_node(candidate.path_ab.from_node_id)
            node_ba = self.cpg.find_node(candidate.path_ba.from_node_id)

            if not node_ab or not node_ba:
                continue

            # 使用 is_concurrent 谓词检查（如果 pattern 中定义了）
            if concurrent_events:
                concurrent, _, info = self._check_relation(g, "is_concurrent", node_ab, node_ba)
                if not concurrent:
                    continue
            else:
                # 如果没有定义并发检查，检查是否在不同函数
                if candidate.path_ab.function == candidate.path_ba.function:
                    continue
                info = {"reason": "different_functions"}

            # 检查 not_same_obj 约束
            if not_same_obj_vars:
                if candidate.lock_a == candidate.lock_b:
                    continue

            # 生成报告
            sf, sl, sfn = _node_loc(node_ab)
            cf, cl, cfn = _node_loc(node_ba)

            out.append(
                BugReport(
                    kind="V4PatternViolation",
                    pattern=pattern.name,
                    predicate="lock_order_inversion",
                    source_node_id=candidate.path_ab.from_node_id,
                    sink_node_id=candidate.path_ba.from_node_id,
                    path_node_ids=[
                        candidate.path_ab.from_node_id,
                        candidate.path_ab.to_node_id,
                        candidate.path_ba.from_node_id,
                        candidate.path_ba.to_node_id,
                    ],
                    message=f"Lock order inversion: {candidate.lock_a} <-> {candidate.lock_b}",
                    extra={
                        "source": {"file": sf, "line": sl, "function": sfn},
                        "sink": {"file": cf, "line": cl, "function": cfn},
                        "lock_a": candidate.lock_a,
                        "lock_b": candidate.lock_b,
                        "path_ab": {
                            "from_node": candidate.path_ab.from_node_id,
                            "to_node": candidate.path_ab.to_node_id,
                            "function": candidate.path_ab.function,
                        },
                        "path_ba": {
                            "from_node": candidate.path_ba.from_node_id,
                            "to_node": candidate.path_ba.to_node_id,
                            "function": candidate.path_ba.function,
                        },
                        "concurrent_info": info,
                        "ldg_optimized": True,
                        "dsl_structure": structure,
                    },
                )
            )

        ldg_elapsed = time.time() - ldg_start
        print(f"  [LDG] Completed in {ldg_elapsed:.2f}s, found {len(out)} verified deadlocks")

        return out

    def _candidate_path(
        self,
        g: ACPG,
        source: Node,
        target: Node,
        edge_types: Tuple[EdgeType, ...],
    ) -> Tuple[Optional[List[str]], Dict[str, object]]:
        # 1) Try a normal forward ACPG path first.
        path = g.bfs_path([source], {target.id}, edge_types=edge_types)
        if path is not None:
            info = self._build_path_info(path, [{"direction": "forward", "node_ids": path}])
            return path, info
        # 2) If no forward path, try a "reverse-to-spawn then forward" bridge.
        path, segments = self._spawn_bridge_path(g, source, target, edge_types=edge_types)
        if path is None:
            return None, {}
        info = self._build_path_info(path, segments)
        return path, info

    def _must_order(self, before: Node, after: Node) -> bool:
        if before.id == after.id:
            return True
        key = (before.id, after.id)
        if key in self._must_order_cache:
            return self._must_order_cache[key]
        edge_types = (EdgeType.CFG, EdgeType.CG, EdgeType.SPAWN, EdgeType.SYNC_BARRIER)
        g = ACPG(self.cpg)
        path = g.bfs_path([before], {after.id}, edge_types=edge_types)
        ok = path is not None
        self._must_order_cache[key] = ok
        return ok

    def _spawn_bridge_path(
        self,
        g: ACPG,
        source: Node,
        target: Node,
        edge_types: Tuple[EdgeType, ...],
    ) -> Tuple[Optional[List[str]], List[Dict[str, object]]]:
        # Reverse traversal within the source thread to reach a SPAWN edge,
        # then forward traversal in the parent thread to the target.
        backward_edge_types = (EdgeType.CFG, EdgeType.CG)
        q: Deque[Node] = deque([source])
        parent: Dict[str, Optional[str]] = {source.id: None}

        best_path: Optional[List[str]] = None
        best_segments: List[Dict[str, object]] = []

        while q:
            cur = q.popleft()

            # If current node has incoming SPAWN edges, try bridging to parent.
            for e in cur.get_in_edges():
                edge_type = e.edge_type if isinstance(e.edge_type, str) else e.edge_type.name
                if str(edge_type).upper() != "SPAWN":
                    continue
                if not e.from_node:
                    continue
                spawn_parent = e.from_node

                # Forward path from spawn parent to target.
                fwd = g.bfs_path([spawn_parent], {target.id}, edge_types=edge_types)
                if fwd is None:
                    continue

                back = self._reconstruct_backward_path(parent, cur.id)
                if not back:
                    continue
                # Combine: source -> ... -> cur -> spawn_parent -> ... -> target
                combined = back + [spawn_parent.id] + fwd[1:]
                segments = [
                    {"direction": "reverse", "node_ids": back},
                    {"direction": "spawn_reverse", "node_ids": [cur.id, spawn_parent.id]},
                    {"direction": "forward", "node_ids": fwd},
                ]
                if best_path is None or len(combined) < len(best_path):
                    best_path = combined
                    best_segments = segments

            # Continue reverse BFS within the same thread context.
            for pred in g.predecessors(cur, edge_types=backward_edge_types):
                if pred.id in parent:
                    continue
                parent[pred.id] = cur.id
                q.append(pred)

        return best_path, best_segments

    def _reconstruct_backward_path(self, parent: Dict[str, Optional[str]], node_id: str) -> List[str]:
        # parent map is built by reverse BFS: child -> parent points toward source.
        path: List[str] = []
        cur: Optional[str] = node_id
        while cur is not None:
            path.append(cur)
            cur = parent.get(cur)
        path.reverse()
        return path

    def _build_path_info(self, path: List[str], segments: List[Dict[str, object]]) -> Dict[str, object]:
        nodes = [self.cpg.find_node(nid) for nid in path]
        nodes = [n for n in nodes if n is not None]
        node_index = {n.id: n for n in nodes}

        edges: List[Dict[str, object]] = []
        for seg in segments:
            direction = seg.get("direction")
            seg_nodes = seg.get("node_ids") or []
            for i in range(len(seg_nodes) - 1):
                a_id = seg_nodes[i]
                b_id = seg_nodes[i + 1]
                a = node_index.get(a_id)
                b = node_index.get(b_id)
                edge_type = "UNKNOWN"
                if direction == "spawn_reverse":
                    edge_type = "SPAWN"
                elif direction == "reverse":
                    edge_type = self._edge_type_between(b, a)
                else:
                    edge_type = self._edge_type_between(a, b)
                edges.append(
                    {
                        "from": self._node_statement(a) if a else "",
                        "to": self._node_statement(b) if b else "",
                        "edge_type": edge_type,
                        "direction": direction,
                    }
                )

        constraints: List[str] = []
        for e in edges:
            if e["edge_type"] in {"SPAWN", "SYNC_BARRIER"}:
                constraints.append(
                    f"{e['edge_type']} edge {e['from']} -> {e['to']} (direction={e['direction']})"
                )

        segment_views: List[Dict[str, object]] = []
        for seg in segments:
            seg_nodes = seg.get("node_ids") or []
            segment_views.append(
                {
                    "direction": seg.get("direction"),
                    "statements": [self._node_statement(node_index.get(nid)) for nid in seg_nodes if nid in node_index],
                }
            )

        path_nodes: List[Dict[str, object]] = []
        for nid in path:
            n = node_index.get(nid)
            if not n:
                continue
            file, line, func = _node_loc(n)
            sig = (n.get_signature() or "").strip()
            path_nodes.append(
                {
                    "statement": self._format_statement(file, line, sig),
                }
            )

        return {
            "segments": segment_views,
            "edges": edges,
            "constraints": constraints,
            "nodes": path_nodes,
        }

    def _edge_type_between(self, a: Optional[Node], b: Optional[Node]) -> str:
        if not a or not b:
            return "UNKNOWN"
        for e in a.get_out_edges():
            if e.to_node and e.to_node.id == b.id:
                edge_type = e.edge_type if isinstance(e.edge_type, str) else e.edge_type.name
                return str(edge_type).upper()
        return "UNKNOWN"

    def _node_statement(self, node: Optional[Node]) -> str:
        if not node:
            return "<unknown>"
        file, line, _ = _node_loc(node)
        sig = (node.get_signature() or "").strip()
        return self._format_statement(file, line, sig)

    def _format_statement(self, file: str, line: int, sig: str) -> str:
        if not sig:
            sig = "<unknown>"
        stmt = sig.replace("\n", " ").strip()
        if len(stmt) > 160:
            stmt = stmt[:157] + "..."
        loc = f"{file}:{line}" if file or line else ""
        return f"{loc} {stmt}".strip()

    def _check_guarded_by(self, action: Node, guard: Node) -> Tuple[bool, Optional[List[str]]]:
        """
        检查 guard 是否保护 action。

        首先尝试同函数内的 CFG 支配检查，若失败则尝试调用链检查。
        """
        # 1) 同函数内 CFG 支配检查
        ok, path = self._check_guarded_by_same_function(action, guard)
        if ok:
            return ok, path

        # 2) 调用链检查：guard 在调用者函数中
        ok, path = self._check_guarded_by_callchain(action, guard)
        if ok:
            return ok, path

        return False, None

    def _check_guarded_by_same_function(self, action: Node, guard: Node) -> Tuple[bool, Optional[List[str]]]:
        """
        同函数内的 CFG 支配检查。

        要求：
        1. action 和 guard 在同一函数内
        2. 从函数入口可达 guard
        3. 从函数入口到 action 的所有路径都必须经过 guard
        """
        action_fn = self._node_function(action)
        guard_fn = self._node_function(guard)
        if not action_fn or action_fn != guard_fn:
            return False, None
        if action.id == guard.id:
            return True, [action.id]

        entries = self._get_function_entries(action_fn)
        if not entries:
            return False, None

        action_reachable = False
        for entry in entries:
            if not self._cfg_reachable(entry, action, action_fn, block=None):
                continue
            action_reachable = True
            if not self._cfg_reachable(entry, guard, action_fn, block=None):
                return False, None
            if self._cfg_reachable(entry, action, action_fn, block=guard):
                return False, None

        if not action_reachable:
            return False, None

        path = self._cfg_path(guard, action, action_fn)
        return True, path

    def _event_group_compatible(
        self,
        instances: List[EventInstance],
        constraints: Optional[List[BindingConstraint]] = None,
    ) -> bool:
        merged: Dict[str, str] = {}
        for idx, inst in enumerate(instances):
            for prev in instances[:idx]:
                if not self._bindings_compatible(inst.user_binding, prev.user_binding):
                    return False
                if not self._bindings_allowed(inst, prev):
                    return False
            merged.update(inst.user_binding or {})
        if constraints and not self._check_binding_constraints(constraints, merged):
            return False
        return True

    def _first_compatible_event_node(
        self,
        action_inst: EventInstance,
        candidates: List[EventInstance],
    ) -> Optional[Node]:
        for inst in candidates:
            if not self._event_group_compatible([action_inst, inst]):
                continue
            node = self.cpg.find_node(inst.node_id)
            if node:
                return node
        return None

    def _lock_unlock_bindings_match(
        self,
        lock_inst: EventInstance,
        unlock_inst: EventInstance,
    ) -> bool:
        lock_binding = lock_inst.user_binding or {}
        unlock_binding = unlock_inst.user_binding or {}
        if not lock_binding or not unlock_binding:
            return True
        shared = set(lock_binding.keys()) & set(unlock_binding.keys())
        if not shared:
            return False
        return any(lock_binding.get(k) == unlock_binding.get(k) for k in shared)

    def _check_bracketed_by(
        self,
        action_inst: EventInstance,
        lock_insts: List[EventInstance],
        unlock_insts: List[EventInstance],
        constraints: Optional[List[BindingConstraint]] = None,
    ) -> Tuple[bool, Optional[Node], Optional[Node], Optional[List[str]]]:
        """
        检查 action 是否被某对 (lock, unlock) 包围保护。

        语义：存在 lock ∈ lock_nodes, unlock ∈ unlock_nodes，使得：
        1. happens_before(lock, action) 且 happens_before(action, unlock)
        2. action/lock/unlock 的显式绑定兼容（例如同一个 $dev）
        3. lock 和 unlock 在同一函数内（或 lock 在调用链上）
        4. lock 是距离 action 最近的配对 lock

        返回：(satisfied, matched_lock, matched_unlock, path)
        """
        action = self.cpg.find_node(action_inst.node_id)
        if not action:
            return False, None, None, None
        action_fn = self._node_function(action)

        # 调试: 打印函数名 (仅在环境变量 DEBUG_BRACKETED=1 时启用)
        debug_bracketed = os.getenv("DEBUG_BRACKETED", "0") == "1"
        if debug_bracketed:
            props = action.properties or {}
            action_file = props.get('file', props.get('belongFile', '?'))
            action_line = props.get('lineno', '?')
            print(f"[DEBUG bracketed_by] action: {action_file}:{action_line}, function={action_fn}")
            print(f"  lock_events: {len(lock_insts)}, unlock_events: {len(unlock_insts)}")

        if not action_fn:
            if debug_bracketed:
                print(f"  -> action_fn is None, returning False")
            return False, None, None, None

        g = ACPG(self.cpg)
        edge_types = (EdgeType.CFG, EdgeType.CG)

        # 策略：在同一函数内找到包围 action 的 lock/unlock 对
        # 1) 找到同一函数内、在 action 之前的 lock
        # 2) 找到同一函数内、在 action 之后的 unlock
        # 3) 检查 lock -> action -> unlock 路径

        candidate_locks = []
        for lock_inst in lock_insts:
            if not self._event_group_compatible([action_inst, lock_inst], constraints):
                continue
            lock = self.cpg.find_node(lock_inst.node_id)
            if not lock:
                continue
            lock_fn = self._node_function(lock)
            if lock_fn != action_fn:
                continue
            # 检查 lock -> action 是否可达
            path = g.bfs_path([lock], {action.id}, edge_types=edge_types)
            if path:
                candidate_locks.append((lock, lock_inst, path))

        if not candidate_locks:
            # 也检查调用链上的 lock（lock 在调用者函数中）
            for lock_inst in lock_insts:
                if not self._event_group_compatible([action_inst, lock_inst], constraints):
                    continue
                lock = self.cpg.find_node(lock_inst.node_id)
                if not lock:
                    continue
                lock_fn = self._node_function(lock)
                if not lock_fn or lock_fn == action_fn:
                    continue
                # 检查 lock 是否在调用 action_fn 的路径上
                if self._function_may_call(lock_fn, action_fn):
                    call_sites = self._find_call_sites(lock_fn, action_fn)
                    for cs in call_sites:
                        # 检查 lock 是否在 call_site 之前
                        cs_node = self.cpg.find_node(cs)
                        if cs_node:
                            path = g.bfs_path([lock], {cs_node.id}, edge_types=edge_types)
                            if path:
                                candidate_locks.append((lock, lock_inst, path + [action.id]))
                                break

        if not candidate_locks:
            return False, None, None, None

        # 找到同一函数内、在 action 之后的 unlock
        for lock, lock_inst, lock_path in candidate_locks:
            lock_fn = self._node_function(lock)

            for unlock_inst in unlock_insts:
                if not self._lock_unlock_bindings_match(lock_inst, unlock_inst):
                    continue
                if not self._event_group_compatible([action_inst, lock_inst, unlock_inst], constraints):
                    continue
                unlock = self.cpg.find_node(unlock_inst.node_id)
                if not unlock:
                    continue
                unlock_fn = self._node_function(unlock)

                # unlock 必须在 lock 所在函数内（或如果 lock 在调用者，unlock 也应在调用者）
                if lock_fn == action_fn:
                    # lock 在同一函数，unlock 也应在同一函数
                    if unlock_fn != action_fn:
                        continue
                else:
                    # lock 在调用者函数，unlock 也应在同一调用者函数
                    if unlock_fn != lock_fn:
                        continue

                # 检查 action -> unlock 是否可达
                unlock_path = g.bfs_path([action], {unlock.id}, edge_types=edge_types)
                if unlock_path:
                    full_path = lock_path + unlock_path[1:]  # 避免 action 重复
                    return True, lock, unlock, full_path

        return False, None, None, None

    def _check_guarded_by_callchain(self, action: Node, guard: Node) -> Tuple[bool, Optional[List[str]]]:
        """
        检查 guard 是否在调用链上保护 action。

        策略：
        1. guard 和 action 在不同函数
        2. 存在从 guard 所在函数到 action 所在函数的调用路径
        3. guard 在调用点之前执行

        这允许检测如下模式：
        - 调用者函数中获取锁 (guard)
        - 被调用函数中访问资源 (action)
        """
        action_fn = self._node_function(action)
        guard_fn = self._node_function(guard)

        # 必须在不同函数
        if not action_fn or not guard_fn or action_fn == guard_fn:
            return False, None

        # 检查是否存在 guard_fn -> ... -> action_fn 的调用路径
        if not self._function_may_call(guard_fn, action_fn):
            return False, None

        # 检查 guard 是否在调用点之前
        # 找到 guard_fn 中调用 action_fn 的节点
        call_sites = self._find_call_sites(guard_fn, action_fn)
        if not call_sites:
            # 可能是间接调用，保守地认为 guard 有效
            return True, [guard.id, action.id]

        # 检查 guard 是否在所有调用点之前
        entries = self._get_function_entries(guard_fn)
        for entry in entries:
            if not self._cfg_reachable(entry, guard, guard_fn, block=None):
                continue
            for call_site in call_sites:
                # guard 必须在调用点之前
                if not self._cfg_reachable(guard, call_site, guard_fn, block=None):
                    continue
                # 调用点不能绕过 guard 到达
                if self._cfg_reachable(entry, call_site, guard_fn, block=guard):
                    return False, None
                return True, [guard.id, call_site.id, action.id]

        return False, None

    def _function_may_call(self, caller_fn: str, callee_fn: str, max_depth: int = 3) -> bool:
        """
        检查 caller_fn 是否可能调用 callee_fn（直接或间接）。

        使用 BFS 搜索调用图，限制深度以避免过度搜索。
        """
        if caller_fn == callee_fn:
            return True

        # 缓存检查
        cache_key = (caller_fn, callee_fn)
        if hasattr(self, '_call_graph_cache'):
            if cache_key in self._call_graph_cache:
                return self._call_graph_cache[cache_key]
        else:
            self._call_graph_cache: Dict[Tuple[str, str], bool] = {}

        # BFS 搜索
        visited: Set[str] = set()
        queue: Deque[Tuple[str, int]] = deque([(caller_fn, 0)])

        while queue:
            fn, depth = queue.popleft()
            if fn in visited:
                continue
            visited.add(fn)

            if depth > max_depth:
                continue

            # 获取该函数的所有调用目标
            callees = self._get_function_callees(fn)
            for callee in callees:
                if callee == callee_fn:
                    self._call_graph_cache[cache_key] = True
                    return True
                if callee not in visited:
                    queue.append((callee, depth + 1))

        self._call_graph_cache[cache_key] = False
        return False

    def _get_function_callees(self, fn_name: str) -> Set[str]:
        """
        获取函数 fn_name 中所有调用的目标函数。
        """
        if hasattr(self, '_func_callees_cache') and fn_name in self._func_callees_cache:
            return self._func_callees_cache[fn_name]

        if not hasattr(self, '_func_callees_cache'):
            self._func_callees_cache: Dict[str, Set[str]] = {}

        callees: Set[str] = set()
        for node in self.cpg.get_all_nodes():
            if self._node_function(node) != fn_name:
                continue
            for edge in node.get_out_edges():
                edge_type = edge.edge_type if isinstance(edge.edge_type, str) else edge.edge_type.name
                if str(edge_type).upper() == "CG" and edge.to_node:
                    callee = self._node_function(edge.to_node)
                    if callee:
                        callees.add(callee)

        self._func_callees_cache[fn_name] = callees
        return callees

    def _find_call_sites(self, caller_fn: str, callee_fn: str) -> List[Node]:
        """
        在 caller_fn 中找到调用 callee_fn 的节点。
        """
        call_sites: List[Node] = []
        for node in self.cpg.get_all_nodes():
            if self._node_function(node) != caller_fn:
                continue
            for edge in node.get_out_edges():
                edge_type = edge.edge_type if isinstance(edge.edge_type, str) else edge.edge_type.name
                if str(edge_type).upper() == "CG" and edge.to_node:
                    if self._node_function(edge.to_node) == callee_fn:
                        call_sites.append(node)
                        break
        return call_sites

    def _node_function(self, node: Node) -> str:
        """
        获取节点所属的函数名。

        C2Graph 只在函数定义节点上存储 functionDefName，普通语句节点没有这个属性。
        使用预先构建的缓存来快速查找。
        """
        # 确保缓存已构建
        if not hasattr(self, '_node_fn_cache'):
            self._build_node_function_cache()

        props = node.properties or {}
        file = (props.get("belongFile") or props.get("file") or props.get("fileName") or "") or ""
        try:
            line = int(props.get("lineno") or props.get("line") or props.get("lineNumber") or 0)
        except (TypeError, ValueError):
            line = 0

        # Prefer source-range inference when the CPG gives us a concrete file
        # and line.  CFG propagation can occasionally bleed across adjacent
        # helpers in C2Graph output, while the source location is the evidence
        # shown in reports and used by lexical predicates.
        inferred = self._infer_function_name(file, line)
        if inferred:
            self._node_fn_cache[node.id] = inferred
            return inferred

        fn = self._node_fn_cache.get(node.id, "")
        return fn

    def _build_node_function_cache(self):
        """
        构建节点到函数名的映射缓存。

        策略：
        1. 找到所有函数定义节点（有 functionDefName 属性）
        2. 从每个函数定义节点开始，正向遍历 CFG 边，标记所有可达节点属于该函数
        """
        self._node_fn_cache = {}

        # 第一步：找到所有函数定义节点
        func_def_nodes = []
        for node in self.cpg.get_all_nodes():
            fn_name = _function_def_name_from_node(node)
            if fn_name:
                func_def_nodes.append((node, fn_name))
                self._node_fn_cache[node.id] = fn_name

        # 第二步：从每个函数定义节点开始正向遍历 CFG
        for func_node, fn_name in func_def_nodes:
            visited = {func_node.id}
            stack = [func_node]

            while stack:
                cur = stack.pop()

                # 遍历所有出边
                for edge in cur.get_out_edges():
                    edge_type = edge.edge_type if isinstance(edge.edge_type, str) else edge.edge_type.name
                    # 只跟随 CFG 边（不跟随 CG 边，避免跨函数）
                    if str(edge_type).upper() != "CFG":
                        continue
                    if not edge.to_node:
                        continue
                    if edge.to_node.id in visited:
                        continue

                    # 检查目标节点是否已经属于另一个函数（避免覆盖）
                    if edge.to_node.id in self._node_fn_cache:
                        continue

                    visited.add(edge.to_node.id)
                    self._node_fn_cache[edge.to_node.id] = fn_name
                    stack.append(edge.to_node)

    def _get_function_entries(self, fn_name: str) -> List[Node]:
        if fn_name in self._func_entry_cache:
            return self._func_entry_cache[fn_name]
        nodes = [n for n in self.cpg.get_all_nodes() if self._node_function(n) == fn_name]
        entries: List[Node] = []
        for n in nodes:
            incoming = False
            for e in n.get_in_edges():
                edge_type = e.edge_type if isinstance(e.edge_type, str) else e.edge_type.name
                if str(edge_type).upper() != "CFG":
                    continue
                if e.from_node and self._node_function(e.from_node) == fn_name:
                    incoming = True
                    break
            if not incoming:
                entries.append(n)
        if not entries:
            entries = nodes[:1] if nodes else []
        self._func_entry_cache[fn_name] = entries
        return entries

    def _cfg_successors(self, node: Node, fn_name: str) -> List[Node]:
        out: List[Node] = []
        for e in node.get_out_edges():
            edge_type = e.edge_type if isinstance(e.edge_type, str) else e.edge_type.name
            if str(edge_type).upper() != "CFG":
                continue
            if not e.to_node:
                continue
            if self._node_function(e.to_node) != fn_name:
                continue
            out.append(e.to_node)
        return out

    def _cfg_reachable(self, start: Node, target: Node, fn_name: str, block: Optional[Node]) -> bool:
        if block and start.id == block.id:
            return False
        seen: Set[str] = set()
        stack = [start]
        while stack:
            cur = stack.pop()
            if cur.id in seen:
                continue
            seen.add(cur.id)
            if cur.id == target.id:
                return True
            for nxt in self._cfg_successors(cur, fn_name):
                if block and nxt.id == block.id:
                    continue
                stack.append(nxt)
        return False

    def _cfg_path(self, start: Node, target: Node, fn_name: str) -> Optional[List[str]]:
        seen: Set[str] = set()
        stack: List[Tuple[Node, List[str]]] = [(start, [start.id])]
        while stack:
            cur, path = stack.pop()
            if cur.id in seen:
                continue
            seen.add(cur.id)
            if cur.id == target.id:
                return path
            for nxt in self._cfg_successors(cur, fn_name):
                if nxt.id in seen:
                    continue
                stack.append((nxt, path + [nxt.id]))
        return None

    def _bindings_compatible(self, a: Dict[str, str], b: Dict[str, str]) -> bool:
        if not a or not b:
            return True
        shared = set(a.keys()) & set(b.keys())
        for k in shared:
            if a.get(k) != b.get(k):
                return False
        return True

    def _check_binding_constraints(
        self, constraints: List[BindingConstraint], merged_binding: Dict[str, str]
    ) -> bool:
        """
        检查 binding 约束是否满足。

        支持的约束类型:
        - not_equal($a, $b): $a 和 $b 的绑定值必须不同
        - equal($a, $b): $a 和 $b 的绑定值必须相同
        - same_obj($a, $b): $a 和 $b 必须指向同一对象（轻量归一化比较）
        - not_same_obj($a, $b): $a 和 $b 不能指向同一对象
        - contains($container, $member): $member 是 $container 的成员字段
        - member_of($member, $container): $member 是 $container 的成员字段（反向语义）
        - spawn_kind_is($callback, "timer"): callback 来源必须是指定 spawn kind

        返回 True 如果所有约束都满足，否则返回 False。
        """
        for c in constraints:
            left_val = self._resolve_constraint_expr(c.left, merged_binding)
            right_val = self._resolve_constraint_expr(c.right, merged_binding)

            # 如果任一值未绑定，跳过约束检查（保守策略：允许通过）
            if left_val is None or right_val is None:
                continue

            if c.kind == "not_equal":
                # 值必须不同
                if left_val == right_val:
                    return False
            elif c.kind == "equal":
                # 值必须相同
                if left_val != right_val:
                    return False
            elif c.kind == "same_obj":
                if not self._same_object_value(left_val, right_val):
                    return False
            elif c.kind == "not_same_obj":
                if self._same_object_value(left_val, right_val):
                    return False
            elif c.kind == "contains":
                # left_val (container) 必须包含 right_val (member)
                if not self._is_member_of_container(right_val, left_val):
                    return False
            elif c.kind == "member_of":
                # left_val (member) 必须是 right_val (container) 的成员
                if not self._is_member_of_container(left_val, right_val):
                    return False
            elif c.kind == "spawn_kind_is":
                left_key = self._expr_to_binding_name(c.left)
                expected_kind = right_val
                actual_kind = merged_binding.get(f"{left_key}.__spawn_kind")
                if actual_kind is None:
                    actual_kind = merged_binding.get("__spawn_kind")
                if actual_kind is None:
                    continue
                if str(actual_kind) != str(expected_kind):
                    return False
        return True

    def _is_member_of_container(self, member_expr: str, container_expr: str) -> bool:
        """
        检查 member_expr 是否是 container_expr 的成员字段。

        例如：
        - _is_member_of_container("dev->tx_work", "dev") -> True
        - _is_member_of_container("priv->work", "priv") -> True
        - _is_member_of_container("work", "dev") -> False (无法确定关系)
        - _is_member_of_container("&dev->tx_work", "dev") -> True

        策略：
        1. 规范化两个表达式
        2. 检查 member 是否以 container-> 或 container. 开头
        3. 支持 & 前缀和类型转换
        """
        if not member_expr or not container_expr:
            return False

        # 规范化
        member = self._normalize_expr_for_alias(member_expr)
        container = self._normalize_expr_for_alias(container_expr)

        if not member or not container:
            return False

        # 直接检查前缀关系
        if member.startswith(container + "->") or member.startswith(container + "."):
            return True

        # 检查是否有共同的 base（启发式）
        # 例如：member = "priv->tx_work", container = "priv"
        member_base, _ = self._extract_base_and_field(member)
        if member_base == container:
            return True

        # 检查嵌套情况：member = "dev->priv->work", container = "dev"
        if member_base and member_base.startswith(container + "->"):
            return True
        if member_base and member_base.startswith(container + "."):
            return True

        return False

    def _expr_to_binding_name(self, expr: Expr) -> str:
        """
        将表达式转换为绑定名称。

        支持：
        - NameExpr: 直接返回名称
        - PlaceholderExpr: 返回占位符名称（不带 $）
        - ArgExpr: 返回 arg[index] 格式
        - MemberExpr: 返回 base->field 或 base.field 格式
        """
        if isinstance(expr, NameExpr):
            return expr.name
        if isinstance(expr, PlaceholderExpr):
            return expr.name
        if isinstance(expr, ArgExpr):
            return f"arg[{expr.index}]"
        if isinstance(expr, MemberExpr):
            return f"{expr.base}{expr.op}{expr.field}"
        return ""

    def _resolve_constraint_expr(self, expr: Expr, merged_binding: Dict[str, str]) -> Optional[str]:
        """
        将约束表达式解析为绑定值。
        支持 PlaceholderExpr/NameExpr/ArgExpr/MemberExpr。
        """
        key = self._expr_to_binding_name(expr)
        if key in merged_binding:
            return merged_binding.get(key)

        # 兼容 NameExpr 写成 "$x" 这种字符串场景
        if isinstance(expr, NameExpr):
            name = expr.name
            if (name.startswith('"') and name.endswith('"')) or (name.startswith("'") and name.endswith("'")):
                return name[1:-1]
            if name.startswith("$") and name[1:] in merged_binding:
                return merged_binding.get(name[1:])
            return merged_binding.get(name)
        return None

    def _expr_to_binding_name(self, expr: Expr) -> str:
        """
        将表达式转换为绑定名称。

        支持：
        - NameExpr: 直接返回名称
        - PlaceholderExpr: 返回占位符名称（不带 $）
        - ArgExpr: 返回 arg[index] 格式
        - MemberExpr: 返回 base->field 或 base.field 格式
        """
        if isinstance(expr, NameExpr):
            return expr.name
        if isinstance(expr, PlaceholderExpr):
            return expr.name
        if isinstance(expr, ArgExpr):
            return f"arg[{expr.index}]"
        if isinstance(expr, MemberExpr):
            return f"{expr.base}{expr.op}{expr.field}"
        return ""

    def _normalize_expr_for_alias(self, expr: str) -> str:
        """规范化表达式用于别名检查"""
        if not expr:
            return ""
        # 去除 & 和空格
        expr = expr.strip()
        if expr.startswith("&"):
            expr = expr[1:]
        # 去除多余空格
        expr = re.sub(r"\s+", "", expr)
        return expr

    def _same_object_value(self, left_val: str, right_val: str, context: Dict = None) -> bool:
        """
        增强的对象同一性判断。

        策略：
        1. 规范化后完全相同 -> True
        2. base 相同且最终字段相同 -> True
        3. base 相同但字段不同 -> False（明确区分不同字段）
        4. 支持类型感知的别名分析（通过 context 传入类型信息）
        5. 支持结构体字段偏移比较

        参数：
        - left_val: 左侧值表达式
        - right_val: 右侧值表达式
        - context: 可选的上下文信息，包含类型信息等
        """
        l = self._normalize_expr_for_alias(left_val)
        r = self._normalize_expr_for_alias(right_val)
        if not l or not r:
            return False
        if l == r:
            return True

        # 提取 base 和 field
        l_base, l_field = self._extract_base_and_field(l)
        r_base, r_field = self._extract_base_and_field(r)

        # base 相同且字段相同 -> 同一对象
        if l_base and r_base and l_base == r_base:
            if l_field and r_field:
                if l_field == r_field:
                    return True
                # base 相同但字段不同 -> 明确是不同对象
                return False
            # 只有 base，没有字段
            if not l_field and not r_field:
                return True

        # 检查是否是同一结构体的不同表示形式
        # 例如：dev 和 &dev->dev 可能指向同一对象
        if self._is_container_of_pattern(l, r):
            return True

        # 检查数组索引访问是否相同
        if self._same_array_access(l, r):
            return True

        # 启发式：对象前缀关系（例如 reporter 与 reporter->devlink->lock）
        if self._is_object_prefix(l, r) or self._is_object_prefix(r, l):
            return True

        return False

    def _is_object_prefix(self, prefix_expr: str, full_expr: str) -> bool:
        """
        检查 prefix_expr 是否是 full_expr 的对象前缀。

        例如：
        - reporter 是 reporter->devlink->reporters_lock 的对象前缀
        - dev 是 dev.reg_state 的对象前缀
        """
        if not prefix_expr or not full_expr:
            return False
        if prefix_expr == full_expr:
            return True
        return (
            full_expr.startswith(prefix_expr + "->")
            or full_expr.startswith(prefix_expr + ".")
            or full_expr.startswith(prefix_expr + "[")
        )

    def _extract_base_and_field(self, expr: str) -> Tuple[str, str]:
        """
        从表达式中提取 base 和 field。

        例如：
        - "dev->reg_state" -> ("dev", "reg_state")
        - "sk->sk_lock" -> ("sk", "sk_lock")
        - "dev" -> ("dev", "")
        - "dev->net->ns" -> ("dev->net", "ns")
        """
        if not expr:
            return ("", "")

        # 使用 -> 或 . 分割
        parts = re.split(r"->|\.", expr)
        if len(parts) == 1:
            return (parts[0].strip(), "")

        # 最后一个是 field，其余是 base
        field = parts[-1].strip()
        base = "->".join(parts[:-1]).strip()

        return (base, field)

    def _is_container_of_pattern(self, expr1: str, expr2: str) -> bool:
        """
        检查是否是 container_of 模式。

        Linux 内核中常用 container_of 宏从成员指针获取容器指针。
        例如：
        - "container_of(ptr, struct net_device, dev)" 与 "dev" 可能指向同一对象
        """
        # 检查 container_of 模式
        container_pattern = r"container_of\s*\(\s*([^,]+)\s*,"

        match1 = re.search(container_pattern, expr1)
        match2 = re.search(container_pattern, expr2)

        if match1 and not match2:
            inner = match1.group(1).strip()
            # 检查 inner 是否与 expr2 相关
            if inner in expr2 or expr2 in inner:
                return True

        if match2 and not match1:
            inner = match2.group(1).strip()
            if inner in expr1 or expr1 in inner:
                return True

        return False

    def _same_array_access(self, expr1: str, expr2: str) -> bool:
        """
        检查数组访问是否相同。

        例如：
        - "arr[i]" 和 "arr[i]" -> True
        - "arr[0]" 和 "arr[1]" -> False
        """
        # 提取数组访问模式
        array_pattern = r"(\w+)\s*\[\s*([^\]]+)\s*\]"

        match1 = re.search(array_pattern, expr1)
        match2 = re.search(array_pattern, expr2)

        if match1 and match2:
            arr1, idx1 = match1.groups()
            arr2, idx2 = match2.groups()

            if arr1 == arr2:
                # 相同数组
                if idx1.strip() == idx2.strip():
                    return True
                # 不同索引 -> 不同元素
                # 但如果索引是变量，我们保守地认为可能相同
                if not idx1.isdigit() or not idx2.isdigit():
                    return True  # 保守：变量索引可能相同

        return False

    def _bindings_allowed(self, a: EventInstance, b: EventInstance) -> bool:
        """
        判断两个事件实例的 binding 是否可以匹配。

        策略（保守但明确）：
        1. 如果绑定值是全局变量 → 允许（全局可见）
        2. 如果绑定值是 SPAWN 入口函数的参数 → 允许（跨线程传递）
        3. 如果绑定值是结构体成员访问 (x->field) → 根据 base 判断
        4. 同一函数内的局部变量/参数 → 允许
        5. 其他情况 → 拒绝（避免误报）

        注意：只检查用户显式定义的命名参数 (user_binding)，
        不检查系统自动生成的 arg[N] 形式的绑定。
        """
        # 使用 user_binding 进行跨事件约束检查
        a_user = a.user_binding or {}
        b_user = b.user_binding or {}
        if not a_user or not b_user:
            return True
        shared = set(a_user.keys()) & set(b_user.keys())
        if not shared:
            return True

        a_fn = a.function or self._infer_function_name(a.file, a.line)
        b_fn = b.function or self._infer_function_name(b.file, b.line)

        # 获取 SPAWN 目标函数列表（使用谓词引擎）
        spawn_targets = set()
        if hasattr(self, '_predicate_engine') and self._predicate_engine is not None:
            spawn_targets = self._predicate_engine.get_spawn_targets()

        for k in shared:
            val = a_user.get(k)
            if not val:
                return False
            if a_fn and a_fn == b_fn and val == b_user.get(k):
                continue

            # Case 1: 全局变量
            if val in self._global_symbols:
                continue

            # Case 1b: C/C++ class or struct member fields are shared through
            # the owning object even when C2Graph records only the bare field
            # name for a member-call receiver.
            if val in self._member_symbols:
                continue

            a_node = self.cpg.find_node(a.node_id)
            b_node = self.cpg.find_node(b.node_id)
            a_sig = (a_node.get_signature() if a_node else "") or ""
            b_sig = (b_node.get_signature() if b_node else "") or ""
            if val.endswith("_") and val in a_sig and val in b_sig:
                continue

            # Case 2: SPAWN 入口函数的参数
            if self._is_spawn_entry_param(val, a_fn, spawn_targets) or \
               self._is_spawn_entry_param(val, b_fn, spawn_targets):
                continue

            # Case 3: 结构体成员访问 (x->field 或 x.field)
            if "->" in val or "." in val:
                # 提取 base 部分
                if "->" in val:
                    base = val.split("->")[0].strip()
                else:
                    base = val.split(".")[0].strip()

                # 检查 base 是否是全局或 SPAWN 参数
                if base in self._global_symbols:
                    continue
                if self._is_spawn_entry_param(base, a_fn, spawn_targets) or \
                   self._is_spawn_entry_param(base, b_fn, spawn_targets):
                    continue
                # base 是某个函数的参数
                if self._is_function_param(base, a_fn) or self._is_function_param(base, b_fn):
                    # 如果是同一函数，允许
                    if a_fn and a_fn == b_fn:
                        continue
                    # 跨函数的参数成员访问：如果其中一个是 SPAWN 目标，可能是传递的数据
                    if a_fn in spawn_targets or b_fn in spawn_targets:
                        continue

            # Case 4: 同一函数内的参数/别名
            is_param = self._is_function_param(val, a_fn) or self._is_function_param(val, b_fn)
            is_alias = self._is_param_alias(val, a_fn) or self._is_param_alias(val, b_fn)
            if is_param or is_alias:
                # 同一函数内允许
                if a_fn and a_fn == b_fn:
                    continue
                # 其中一个是 SPAWN 目标函数，参数可能是跨线程传递的
                if a_fn in spawn_targets or b_fn in spawn_targets:
                    continue
                # 不同函数的局部参数，拒绝
                return False

            # Case 5: 其他情况拒绝
            return False

        return True

    def _is_spawn_entry_param(self, name: str, fn: str, spawn_targets: Set[str]) -> bool:
        """
        判断变量是否是 SPAWN 入口函数的参数
        """
        if not fn or fn not in spawn_targets:
            return False
        params = self._func_params.get(fn, set())
        return name in params

    def _is_function_param(self, name: str, fn: str) -> bool:
        if not fn:
            return False
        params = self._func_params.get(fn)
        return bool(params and name in params)

    def _is_param_alias(self, name: str, fn: str) -> bool:
        if not fn:
            return False
        aliases = self._func_param_aliases.get(fn)
        return bool(aliases and name in aliases)

    def _collect_function_params(self) -> Dict[str, Set[str]]:
        out: Dict[str, Set[str]] = {}
        for fn in self.cpg.get_function_nodes():
            fn_name = (fn.properties or {}).get("name")
            sig = (fn.get_signature() or "")
            if not fn_name or not sig or "(" not in sig or ")" not in sig:
                continue
            params_str = sig[sig.find("(") + 1 : sig.rfind(")")]
            params = [p.strip() for p in params_str.split(",") if p.strip()]
            names: Set[str] = set()
            for p in params:
                ids = [i for i in self._ident_re.findall(p) if i not in self._kw]
                if ids:
                    names.add(ids[-1])
            if names:
                out[str(fn_name)] = names
        if not out and self._file_func_defs:
            for defs in self._file_func_defs.values():
                for _, fn_name, params in defs:
                    if params:
                        out.setdefault(fn_name, set()).update(params)
        return out

    def _collect_param_aliases(self) -> Dict[str, Set[str]]:
        out: Dict[str, Set[str]] = {}
        if not self._func_params:
            return out
        nodes_by_fn: Dict[str, List[Node]] = {}
        for n in self.cpg.get_all_nodes():
            props = n.properties or {}
            fn = (props.get("functionName") or props.get("function") or "") or ""
            if not fn:
                fn = self._infer_function_name(
                    (props.get("belongFile") or props.get("file") or props.get("fileName") or "") or "",
                    int(props.get("lineno") or props.get("line") or props.get("lineNumber") or 0),
                )
            if not fn:
                continue
            nodes_by_fn.setdefault(fn, []).append(n)

        for fn, params in self._func_params.items():
            aliases: Set[str] = set()
            changed = True
            known = set(params)
            while changed:
                changed = False
                for n in nodes_by_fn.get(fn, []):
                    sig = (n.get_signature() or "").strip()
                    if not sig:
                        continue
                    m = self._assign_re.search(sig)
                    if not m:
                        continue
                    lhs = sig[: m.start()]
                    rhs = sig[m.end() :]
                    lhs_ids = [i for i in self._ident_re.findall(lhs) if i not in self._kw]
                    rhs_ids = [i for i in self._ident_re.findall(rhs) if i not in self._kw]
                    if not lhs_ids or not rhs_ids:
                        continue
                    lhs_id = lhs_ids[-1]
                    rhs_id = rhs_ids[0]
                    if rhs_id in known and lhs_id not in known:
                        known.add(lhs_id)
                        aliases.add(lhs_id)
                        changed = True
            if aliases:
                out[fn] = aliases
        return out

    def _collect_file_function_defs(self) -> Dict[str, List[Tuple[int, str, Set[str]]]]:
        defs: Dict[str, List[Tuple[int, str, Set[str]]]] = {}
        fn_re = re.compile(r"^\s*[A-Za-z_][\w\s\*]*\s+([A-Za-z_]\w*)\s*\(([^)]*)\)")
        for n in self.cpg.get_all_nodes():
            props = n.properties or {}
            fn_name = _function_def_name_from_node(n)
            if not fn_name:
                continue
            file = (props.get("belongFile") or props.get("file") or props.get("fileName") or "") or ""
            line = int(props.get("lineno") or props.get("line") or props.get("lineNumber") or 0)
            if not file or line <= 0:
                continue
            sig = (n.get_signature() or "").strip()
            params_str = ""
            if "(" in sig and ")" in sig:
                params_str = sig[sig.find("(") + 1 : sig.rfind(")")]
            params = [p.strip() for p in params_str.split(",") if p.strip() and p.strip() != "void"]
            names: Set[str] = set()
            for p in params:
                ids = [i for i in self._ident_re.findall(p) if i not in self._kw]
                if ids:
                    names.add(ids[-1])
            file_key = os.path.splitext(os.path.basename(str(file)))[0] or str(file)
            defs.setdefault(file_key, []).append((line, str(fn_name), names))

        if self._source_paths:
            for path in self._source_paths:
                file_key = os.path.splitext(os.path.basename(path))[0]
                try:
                    with open(path, "r", encoding="utf-8", errors="ignore") as f:
                        lines = f.readlines()
                except Exception:
                    continue
                buf = ""
                start_line = 0
                brace_depth = 0
                for idx, line in enumerate(lines, start=1):
                    if brace_depth == 0:
                        if not buf:
                            if "(" not in line:
                                continue
                            buf = line.rstrip()
                            start_line = idx
                        else:
                            buf = f"{buf} {line.strip()}"
                        if "{" not in line:
                            if ";" in line:
                                buf = ""
                                start_line = 0
                            continue
                        sig = buf
                        buf = ""
                        if ";" in sig:
                            continue
                        fn_name = _function_name_from_source_signature(sig)
                        if not fn_name:
                            continue
                        if "(" not in sig or ")" not in sig:
                            continue
                        params_str = sig[sig.find("(") + 1 : sig.rfind(")")]
                        params = [p.strip() for p in params_str.split(",") if p.strip() and p.strip() != "void"]
                        names: Set[str] = set()
                        for p in params:
                            ids = [i for i in self._ident_re.findall(p) if i not in self._kw]
                            if ids:
                                names.add(ids[-1])
                        defs.setdefault(file_key, []).append((start_line, fn_name, names))
                        brace_depth = line.count("{") - line.count("}")
                        continue
                    brace_depth += line.count("{") - line.count("}")
                    if brace_depth < 0:
                        brace_depth = 0
        else:
            for n in self.cpg.get_all_nodes():
                props = n.properties or {}
                file = (props.get("belongFile") or props.get("file") or props.get("fileName") or "") or ""
                line = int(props.get("lineno") or props.get("line") or props.get("lineNumber") or 0)
                if not file or line <= 0:
                    continue
                sig = (n.get_signature() or "").strip()
                if not sig or ";" in sig:
                    continue
                m = fn_re.match(sig)
                if not m:
                    continue
                fn_name = m.group(1)
                params_str = m.group(2)
                params = [p.strip() for p in params_str.split(",") if p.strip() and p.strip() != "void"]
                names: Set[str] = set()
                for p in params:
                    ids = [i for i in self._ident_re.findall(p) if i not in self._kw]
                    if ids:
                        names.add(ids[-1])
                defs.setdefault(file, []).append((line, fn_name, names))
        for file, items in defs.items():
            defs[file] = sorted(items, key=lambda x: x[0])
        return defs

    def _infer_function_name(self, file: str, line: int) -> str:
        if not file or line <= 0:
            return ""
        file_key = os.path.splitext(os.path.basename(file))[0]
        items = self._file_func_defs.get(file_key) or self._file_func_defs.get(file)
        if not items:
            return ""
        best = ""
        best_line = -1
        for def_line, fn_name, _ in items:
            if def_line <= line and def_line >= best_line:
                best_line = def_line
                best = fn_name
        return best

    def _collect_global_symbols(self) -> Set[str]:
        out: Set[str] = set()
        for n in self.cpg.get_all_nodes():
            props = n.properties or {}
            fn = (props.get("functionName") or props.get("function") or "") or ""
            if fn:
                continue
            if "Declaration" not in (n.stmt_type or ""):
                continue
            sig = (n.get_signature() or "").strip()
            if not sig:
                continue
            ids = [i for i in self._ident_re.findall(sig) if i not in self._kw]
            if ids:
                out.add(ids[-1])
        return out

    def _collect_member_symbols(self) -> Set[str]:
        out: Set[str] = set()
        for n in self.cpg.get_all_nodes():
            props = n.properties or {}
            fn = (props.get("functionName") or props.get("function") or "") or ""
            if fn:
                continue
            sig = (n.get_signature() or "").strip()
            if not (sig.startswith("class ") or sig.startswith("struct ")):
                continue
            raw_json = props.get("json")
            if isinstance(raw_json, list) and raw_json:
                raw_json = raw_json[0]
            if isinstance(raw_json, str) and raw_json:
                try:
                    data = json.loads(raw_json)
                    for field in data.get("fields", []) or []:
                        name = field.get("name")
                        if name:
                            out.add(str(name))
                except Exception:
                    pass
            if not out:
                ids = [i for i in self._ident_re.findall(sig) if i not in self._kw]
                out.update(i for i in ids if i.endswith("_"))
        return out
