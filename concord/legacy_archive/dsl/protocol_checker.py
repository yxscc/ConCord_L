"""
基于 DSLDesign.md 的 Contract 检查器实现（第一版）。

原则：
- 面向“协议/生命周期/异步语义”，不以老版本的 TAS/状态机 DSL 为核心
- 以 EventGraph(ECFG) 为主，必要时结合 CCPG 的 happens_before / lockset
- 匹配和绑定尽量结构化（func_name/args/thread.context/kind）
"""

from __future__ import annotations

import re
import os
import json
import glob
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Set, Tuple, Any, Iterable

from concord.ccpg import CCPG, Event
from concord.ccpg.event import EventType
# legacy: 旧版 ProtocolChecker 仍依赖历史 DSL IR
from .legacy_spec_ast import Spec, EventDecl, ContractDecl, GateRule, RetireRule, HbRule, FileExistsRule, EventCall
from .protocol_graph import build_event_graph, EventGraph


@dataclass
class ProtocolViolation:
    contract: str
    rule: str  # gate/retire/hb
    message: str
    trigger_event: Optional[Event] = None
    extra: Dict[str, Any] = field(default_factory=dict)


def _unquote(s: str) -> str:
    s = s.strip()
    if (s.startswith('"') and s.endswith('"')) or (s.startswith("'") and s.endswith("'")):
        return s[1:-1]
    return s


def _parse_match_expr(match_expr: str) -> Dict[str, Any]:
    """
    把 DSLDesign.md 的 match 表达式解析为可执行的匹配谓词（轻量级）。

    支持：
    - /regex/
    - "literal" 或 literal（子串匹配）
    - call("name") / call(name)
    - type(NAME) / type == NAME（先按字符串包含，后续可升级为 EventType 精确比较）
    - read("obj->field") / write("obj->field")（精确匹配内存读/写事件 target）
    """
    me = match_expr.strip()
    if not me:
        return {"op": "any"}

    # /.../ regex
    if len(me) >= 2 and me.startswith("/") and me.endswith("/"):
        pat = me[1:-1]
        return {"op": "regex", "re": re.compile(pat)}

    # call(x)
    cm = re.match(r"^\s*call\s*\(\s*(.+?)\s*\)\s*$", me)
    if cm:
        name = _unquote(cm.group(1))
        return {"op": "substr", "s": f"{name}("}

    # type == XXX / type(XXX)
    tm = re.match(r"^\s*type\s*(?:==)?\s*\(?\s*([A-Za-z_]\w*)\s*\)?\s*$", me)
    if tm:
        return {"op": "substr", "s": tm.group(1)}

    # read("x") / write("x")
    rm = re.match(r"^\s*read\s*\(\s*(.+?)\s*\)\s*$", me)
    if rm:
        return {"op": "mem", "mode": "read", "target": _unquote(rm.group(1))}
    wm = re.match(r"^\s*write\s*\(\s*(.+?)\s*\)\s*$", me)
    if wm:
        return {"op": "mem", "mode": "write", "target": _unquote(wm.group(1))}

    # literal substring
    return {"op": "substr", "s": _unquote(me)}


def _event_kind_fallback(e: Event) -> Optional[str]:
    if getattr(e, "kind", None):
        return e.kind
    # 兜底：按读写/类型推断
    if getattr(e, "is_write", False):
        return "write"
    if getattr(e, "is_read", False):
        return "use"
    # 其他不强行猜
    return None


def _event_matches_decl(e: Event, decl: EventDecl) -> bool:
    # kind 过滤
    if decl.kind:
        if _event_kind_fallback(e) != decl.kind:
            return False

    # context 过滤
    if decl.contexts and "Any" not in decl.contexts:
        tctx = e.thread.context if e.thread and hasattr(e.thread, "context") else "Any"
        if tctx not in decl.contexts:
            return False

    m = _parse_match_expr(decl.match)
    op = m.get("op")

    # match: read(...) / write(...)
    if op == "mem":
        mode = m.get("mode")
        target = m.get("target")
        if mode == "read" and not getattr(e, "is_read", False):
            return False
        if mode == "write" and not getattr(e, "is_write", False):
            return False
        if target:
            return str(getattr(e, "target", "")) == target
        return True
    # 允许 match 同时基于“调用签名/类型/元数据/位置(文件/行/函数)”进行过滤
    # 这对减少误报非常关键：spec 可以把匹配范围限制在某个文件/函数/行号附近。
    loc = getattr(e, "location", None)
    loc_file = getattr(loc, "file", "") if loc is not None else ""
    loc_func = getattr(loc, "function", "") if loc is not None else ""
    loc_line = getattr(loc, "line", None) if loc is not None else None
    loc_str = f"{loc_file}:{loc_line}" if loc_file and loc_line is not None else loc_file

    hay = " ".join(
        [
            (e.func_name or ""),
            (e.node.get_signature() if getattr(e, "node", None) else ""),
            (e.type.name if getattr(e, "type", None) else ""),
            (loc_str or ""),
            (loc_func or ""),
            str(getattr(e, "metadata", {}).get("name", "")),
            str(getattr(e, "metadata", {}).get("category", "")),
        ]
    )

    if op == "regex":
        ok = bool(m["re"].search(hay))
        # 可选调试：定位“明明存在事件但 match 没命中”的原因
        dbg_match = os.environ.get("CONCORD_DSL_DEBUG_MATCH", "").strip().lower() in {"1", "true", "yes", "on"}
        if dbg_match and decl.name == "BuggyCreate" and (getattr(e, "func_name", "") == "celix_serviceTracker_createWithOptions"):
            print("\n[DSL][match][debug]")
            print(f"  decl : {decl.name}")
            print(f"  expr : {decl.match}")
            print(f"  ok   : {ok}")
            print(f"  hay  : {hay}")
        return ok
    if op == "substr":
        s = m.get("s") or ""
        return (s in hay) if s else True
    if op == "any":
        return True
    # 没有 match 约束，允许
    return True


def _bind_event_args(decl: EventDecl, e: Event) -> Optional[Dict[str, str]]:
    """
    把 EventDecl 的 params 绑定到实际 event 的 target/args。
    约定（第一版）：
    - 若 decl 有 1 个参数：绑定为 event.target（如果为空则失败）
    - 若 decl 有 N>1 个参数：优先用 event.args 绑定；不足则失败
    """
    if not decl.params:
        return {}

    if len(decl.params) == 1:
        # 约定（增强）：
        # - 对函数调用事件：优先把单参数绑定到第一个实参（更接近“对象实例”语义）
        # - 否则退化绑定到 event.target
        if getattr(e, "type", None) == EventType.FUNCTION_CALL:
            args = list(getattr(e, "args", []) or [])
            if args:
                return {decl.params[0]: str(args[0])}
        if not e.target:
            return None
        return {decl.params[0]: str(e.target)}

    args = list(getattr(e, "args", []) or [])
    if len(args) < len(decl.params):
        return None
    return {p: str(args[i]) for i, p in enumerate(decl.params)}


def _group_events_by_decl(ccpg: CCPG, spec: Spec) -> Dict[str, List[Tuple[Event, Dict[str, str]]]]:
    """
    为每个 EventDecl 收集匹配的事件，并输出 (event, bindings) 列表。
    """
    out: Dict[str, List[Tuple[Event, Dict[str, str]]]] = {name: [] for name in spec.events}
    for e in ccpg.events:
        for name, decl in spec.events.items():
            if not _event_matches_decl(e, decl):
                continue
            bind = _bind_event_args(decl, e)
            if bind is None:
                continue
            out[name].append((e, bind))
    return out


def _extract_ident_tokens(s: str) -> Set[str]:
    """
    从 predicate 中抽取“可能的变量 token”，用于 gate 的启发式 guard 查找。
    """
    tokens = set()
    for m in re.finditer(r"[A-Za-z_]\w*(?:\s*(?:->|\.)\s*[A-Za-z_]\w*)*", s):
        tok = "".join(m.group(0).split())
        if tok in {"if", "while", "for", "return", "sizeof", "NULL", "true", "false"}:
            continue
        tokens.add(tok)
    return tokens


def _bindings_compatible(a: Dict[str, str], b: Dict[str, str]) -> bool:
    """
    判断两个事件绑定是否兼容：
    - 若共享参数名，则共享参数值必须一致
    - 若没有共享参数名，则保守返回 True（允许连接）
    """
    shared = set(a.keys()) & set(b.keys())
    if not shared:
        return True
    return all(a[k] == b[k] for k in shared)


def _dsl_debug_enabled() -> bool:
    v = os.environ.get("CONCORD_DSL_DEBUG", "").strip().lower()
    return v in {"1", "true", "yes", "on"}


def _fmt_node_brief(n: Any) -> str:
    try:
        sig = (n.get_signature() or "").strip()
    except Exception:
        sig = ""
    try:
        fn = n.get_file_name() or ""
    except Exception:
        fn = ""
    try:
        ln = n.get_line_number()
    except Exception:
        ln = None
    loc = f"{fn}:{ln}" if fn or ln is not None else "?:?"
    st = getattr(n, "stmt_type", None) or getattr(n, "get_stmt_type", lambda: "")()
    st = str(st) if st else "?"
    if len(sig) > 180:
        sig = sig[:177] + "..."
    return f"{loc} [{st}] {sig}"


def _try_parse_node_json(n: Any) -> Optional[Dict[str, Any]]:
    """
    C2Graph 在节点 properties 里常放一个 JSON 字符串（key: json）。
    用于区分 Call / FunctionDef / FunExit 等。
    """
    props = getattr(n, "properties", None) or {}
    raw = props.get("json")
    if not raw or not isinstance(raw, str):
        return None
    try:
        return json.loads(raw)
    except Exception:
        return None


def _apply_spec_edges(graph: EventGraph, spec: Spec, event_index: Dict[str, List[Tuple[Event, Dict[str, str]]]]):
    """
    把 DSL 里的 `edge async(Src -> Dst)` 实际加入 ECFG。
    连接的是“事件级”边：src_event 实例 -> dst_event 实例（按绑定兼容性过滤）。
    """
    for edge in spec.edges.values():
        src_list = event_index.get(edge.src_event, [])
        dst_list = event_index.get(edge.dst_event, [])
        if not src_list or not dst_list:
            continue
        for se, sb in src_list:
            for de, db in dst_list:
                if not _bindings_compatible(sb, db):
                    continue
                graph.add_edge(se, de)


class ProtocolChecker:
    def __init__(self, spec: Spec):
        self.spec = spec

    def run(self, ccpg: CCPG) -> List[ProtocolViolation]:
        graph = build_event_graph(ccpg)
        event_index = _group_events_by_decl(ccpg, self.spec)
        if _dsl_debug_enabled():
            print("\n[DSL] EventDecl match counts:")
            for ev_name in sorted(self.spec.events.keys()):
                print(f"  - {ev_name}: {len(event_index.get(ev_name, []))}")
        _apply_spec_edges(graph, self.spec, event_index)

        violations: List[ProtocolViolation] = []
        for cname, contract in self.spec.contracts.items():
            violations.extend(self._check_contract(ccpg, graph, event_index, contract))
        return violations

    def _check_contract(
        self,
        ccpg: CCPG,
        graph: EventGraph,
        event_index: Dict[str, List[Tuple[Event, Dict[str, str]]]],
        contract: ContractDecl,
    ) -> List[ProtocolViolation]:
        outs: List[ProtocolViolation] = []
        for rule in contract.rules:
            if isinstance(rule, GateRule):
                outs.extend(self._check_gate(contract.name, rule, ccpg, event_index))
            elif isinstance(rule, FileExistsRule):
                outs.extend(self._check_file_exists(contract.name, rule, ccpg))
            elif isinstance(rule, RetireRule):
                outs.extend(self._check_retire(contract.name, rule, ccpg, graph, event_index))
            elif isinstance(rule, HbRule):
                outs.extend(self._check_hb(contract.name, rule, ccpg, event_index))
        return outs

    # ---------------- File Exists ----------------
    def _check_file_exists(self, contract_name: str, rule: FileExistsRule, ccpg: CCPG) -> List[ProtocolViolation]:
        """
        file_exists: "path"

        设计目标：
        - 让“项目级” DSL 能表达某些模块/文件必须存在（尤其是 PR 引入大量新文件/模块时）
        - 不依赖 CPG 是否覆盖该目录（避免因建图裁剪导致误报）
        """
        # analysis_root 在 main.py 中设置（target 的绝对路径）
        root = getattr(ccpg, "analysis_root", None)
        if not root:
            return [
                ProtocolViolation(
                    contract=contract_name,
                    rule="file_exists",
                    message="无法检查 file_exists：CCPG 缺少 analysis_root（请通过 main.py 运行）",
                    trigger_event=None,
                    extra={"path": rule.path},
                )
            ]

        p = _unquote(rule.path)
        # 支持 glob（例如 **/remote_provider_mqtt/**）
        pattern = os.path.join(root, p)
        raw_hits = glob.glob(pattern, recursive=True)
        # 关键修复：
        # Python glob 在某些模式（尤其以 "**" 结尾）下可能返回“并不存在的路径”（等价于把通配符当作空匹配）。
        # 这会导致 file_exists 出现“假命中”，从而把本应 violation 的 case 误判为通过。
        hits = [h for h in raw_hits if os.path.exists(h)]

        dbg = _dsl_debug_enabled()
        if dbg:
            # 控制输出长度，避免项目级 glob 太多时刷屏
            dbg_limit = int(os.environ.get("CONCORD_DSL_DEBUG_LIMIT", "20"))
            print("\n[DSL][file_exists]")
            print(f"  contract: {contract_name}")
            print(f"  path    : {p}")
            print(f"  root    : {root}")
            print(f"  pattern : {pattern}")
            print(f"  raw_hits: {len(raw_hits)}")
            if raw_hits and not hits:
                print("  note    : glob 命中但路径均不存在（疑似 '**' 空匹配/假命中），已过滤")
            print(f"  hits(exists): {len(hits)}")
            if hits:
                for h in hits[:dbg_limit]:
                    print(f"    - {h}")

        if hits:
            return []
        return [
            ProtocolViolation(
                contract=contract_name,
                rule="file_exists",
                message=f"缺少必需文件/目录（或 glob 未匹配）：{p}",
                trigger_event=None,
                extra={
                    "analysis_root": root,
                    "pattern": pattern,
                    "raw_hits_count": len(raw_hits),
                },
            )
        ]

    # ---------------- Gate ----------------
    def _check_gate(
        self,
        contract_name: str,
        rule: GateRule,
        ccpg: CCPG,
        event_index: Dict[str, List[Tuple[Event, Dict[str, str]]]],
    ) -> List[ProtocolViolation]:
        """
        gate: E(x) requires P

        第一版实现（可用但保守）：
        - 找到所有匹配 E 的事件点
        - 在语句级 CFG 上，从 event.node 反向搜一段距离，寻找包含 P 关键 token 的 if/guard
        - 若找不到，报告 readiness_gate 风险
        """
        outs: List[ProtocolViolation] = []

        ev_name = rule.call.event_name
        if ev_name not in self.spec.events:
            return [ProtocolViolation(contract=contract_name, rule="gate", message=f"未知事件名: {ev_name}")]

        candidates = event_index.get(ev_name, [])
        pred_tokens = _extract_ident_tokens(rule.predicate)
        pred_raw = "".join(rule.predicate.split())
        pred_norm = pred_raw.strip().strip("()").strip().lower()
        always_false = pred_norm in {"false", "0"}

        dbg = _dsl_debug_enabled()
        dbg_limit = int(os.environ.get("CONCORD_DSL_DEBUG_LIMIT", "20"))
        dbg_printed = 0

        for ev, bind in candidates:
            # gate: E requires false 语义：只要触发点出现，就必然违规（forbidden pattern）。
            if always_false:
                ok, trace = False, {"mode": "always_false_predicate"}
            else:
                ok, trace = self._guard_trace(ev, pred_tokens, pred_raw, max_steps=120)
            if dbg and dbg_printed < dbg_limit:
                dbg_printed += 1
                n = getattr(ev, "node", None)
                nj = _try_parse_node_json(n) if n is not None else None
                ntype = (nj or {}).get("_type") if isinstance(nj, dict) else None
                print("\n[DSL][gate][trace] candidate:")
                print(f"  event: {ev_name} @ {getattr(ev, 'location', '')}")
                if n is not None:
                    print(f"  node : {_fmt_node_brief(n)}")
                    if ntype:
                        print(f"  node_json._type: {ntype}")
                print(f"  bind : {bind}")
                print(f"  pred : {rule.predicate}")
                print(f"  pred_tokens: {sorted(list(pred_tokens))[:20]}")
                if trace:
                    print(f"  visited_cfg_nodes: {trace.get('visited', 0)}")
                    guards = trace.get("guard_candidates", [])
                    if guards:
                        print("  guard_candidates (closest first):")
                        for g in guards[:8]:
                            print(f"    - depth={g.get('depth')}: {g.get('sig')}")
                    path = trace.get("sample_path", [])
                    if path:
                        print("  sample_cfg_backtrace:")
                        for p in path[:12]:
                            print(f"    - {p}")
                print(f"  guarded: {ok}")

            if not ok:
                outs.append(
                    ProtocolViolation(
                        contract=contract_name,
                        rule="gate",
                        message=f"Gate 可能缺失：在 {ev_name} 发生前未观察到对谓词的有效守卫: {rule.predicate}",
                        trigger_event=ev,
                        extra={"binding": bind, "predicate": rule.predicate, "trace": trace or {}},
                    )
                )
        return outs

    def _guard_trace(self, ev: Event, tokens: Set[str], pred_raw: str, max_steps: int) -> Tuple[bool, Dict[str, Any]]:
        node = getattr(ev, "node", None)
        if node is None:
            return False, {"reason": "no_node"}

        # 反向 CFG 遍历（语句级）
        # EdgeType 在 edge.py 中用字符串 "CFG" 存储；这里直接看 edge.edge_type
        visited = set()
        q: List[Tuple[Any, int]] = [(node, 0)]
        # 用于输出一条样例回溯路径
        parent: Dict[Any, Any] = {node: None}
        # 收集遇到的 if/while 作为候选 guard（用于解释为什么没命中）
        guard_candidates: List[Dict[str, Any]] = []

        while q:
            cur, depth = q.pop(0)
            if cur in visited:
                continue
            visited.add(cur)
            if depth > max_steps:
                continue

            sig = (cur.get_signature() or "").strip()
            sig_nospace = "".join(sig.split())

            # guard 启发式：If/While 中包含 predicate 关键 token
            if sig.startswith(("if", "while")):
                guard_candidates.append({"depth": depth, "sig": sig_nospace[:220]})
                if pred_raw and pred_raw in sig_nospace:
                    return True, {
                        "visited": len(visited),
                        "hit": {"depth": depth, "sig": sig_nospace[:240], "mode": "raw_substr"},
                        "guard_candidates": sorted(guard_candidates, key=lambda x: x["depth"])[:20],
                    }
                if tokens and all(t in sig_nospace for t in tokens):
                    return True, {
                        "visited": len(visited),
                        "hit": {"depth": depth, "sig": sig_nospace[:240], "mode": "token_all"},
                        "guard_candidates": sorted(guard_candidates, key=lambda x: x["depth"])[:20],
                    }

            # 继续沿 CFG 入边向前
            for in_edge in cur.get_in_edges():
                et = getattr(in_edge, "edge_type", "")
                et_str = et if isinstance(et, str) else str(et)
                if et_str.lower() != "cfg":
                    continue
                pn = getattr(in_edge, "from_node", None)
                if pn is not None and pn not in visited:
                    if pn not in parent:
                        parent[pn] = cur
                    q.append((pn, depth + 1))

        # 构造一条“从 event 往回”的样例路径（取最后一次出队的 cur）
        sample_path: List[str] = []
        try:
            last = next(iter(list(visited)[-1:]), None)  # best-effort
        except Exception:
            last = None
        # 由于 visited 是 set，这里换一个确定策略：选一个最深的 guard candidate 或任意一个 visited
        # 这里仅用于 debug 展示，不影响判断逻辑
        anchor = None
        if guard_candidates:
            # 找深度最小的 if/while 作为示例锚点（更接近触发点）
            anchor = None
        if anchor is None and visited:
            # 任意取一个
            anchor = next(iter(visited))
        # 从 anchor 回溯到 node
        if anchor is not None:
            cur = anchor
            steps = 0
            while cur is not None and steps < 25:
                sample_path.append(_fmt_node_brief(cur))
                cur = parent.get(cur)
                steps += 1

        return False, {
            "visited": len(visited),
            "guard_candidates": sorted(guard_candidates, key=lambda x: x["depth"])[:20],
            "sample_path": sample_path,
        }

    # ---------------- Retire ----------------
    def _check_retire(
        self,
        contract_name: str,
        rule: RetireRule,
        ccpg: CCPG,
        graph: EventGraph,
        event_index: Dict[str, List[Tuple[Event, Dict[str, str]]]],
    ) -> List[ProtocolViolation]:
        """
        retire: R(obj) requires quiesce via D(obj)

        第一版核心逻辑（面向 teardown_cliff / drain_barrier / async_dispatch_semantics）：
        - 找到所有 retire 事件 R
        - 对每个 R，找对应对象的 quiesce/drain 事件 D
        - 在 EventGraph 上移除 D（作为“必经点”），从 R 反向可达集合里若能触到任何 dispatch/异步激活点，则表示存在“dispatch -> ... -> R”路径不经 D
        """
        outs: List[ProtocolViolation] = []

        r_name = rule.retire_call.event_name
        d_name = rule.quiesce_via_call.event_name
        if r_name not in self.spec.events or d_name not in self.spec.events:
            return [
                ProtocolViolation(
                    contract=contract_name,
                    rule="retire",
                    message=f"未知事件名: retire={r_name} 或 quiesce_via={d_name}",
                )
            ]

        retire_events = event_index.get(r_name, [])
        drain_events = event_index.get(d_name, [])

        # 为快速按对象过滤
        drain_by_obj: Dict[str, Set[Event]] = {}
        for e, bind in drain_events:
            # 默认取第一个绑定值作为对象键
            obj = next(iter(bind.values()), None)
            if not obj:
                continue
            drain_by_obj.setdefault(obj, set()).add(e)

        # dispatch 事件：取 spec 中 kind=dispatch 的所有 event decl
        dispatch_decl_names = [n for n, d in self.spec.events.items() if d.kind == "dispatch"]
        dispatch_events: List[Tuple[Event, Dict[str, str]]] = []
        for n in dispatch_decl_names:
            dispatch_events.extend(event_index.get(n, []))

        dispatch_by_obj: Dict[str, Set[Event]] = {}
        for e, bind in dispatch_events:
            obj = next(iter(bind.values()), None)
            if not obj:
                continue
            dispatch_by_obj.setdefault(obj, set()).add(e)

        for r_ev, r_bind in retire_events:
            obj = next(iter(r_bind.values()), None)
            if not obj:
                continue
            blocked = drain_by_obj.get(obj, set())
            reachable = graph.reachable_reverse(r_ev, blocked=blocked)
            sources = dispatch_by_obj.get(obj, set())
            # 如果能反向触达任何 dispatch -> 存在绕过 drain 的路径
            hit = sources.intersection(reachable)
            if hit:
                outs.append(
                    ProtocolViolation(
                        contract=contract_name,
                        rule="retire",
                        message=f"Lifecycle/Retire 协议可能缺失 quiesce：存在从 dispatch 到 retire 的路径未经过 {d_name}",
                        trigger_event=r_ev,
                        extra={
                            "object": obj,
                            "retire": r_name,
                            "quiesce_via": d_name,
                            "dispatch_sources": [str(e.location) for e in list(hit)[:10]],
                        },
                    )
                )

        return outs

    # ---------------- HB ----------------
    def _check_hb(
        self,
        contract_name: str,
        rule: HbRule,
        ccpg: CCPG,
        event_index: Dict[str, List[Tuple[Event, Dict[str, str]]]],
    ) -> List[ProtocolViolation]:
        """
        hb: A(x) before B(x) [via EdgeName]

        第一版实现：
        - 对每个 (A,B) 同对象绑定，要求 ccpg.happens_before(A,B) 为真
        - via_edge：暂不强制“必须走该 edge”，但会在 extra 中记录，便于后续增强为“经由特定 async edge 的 HB”
        """
        outs: List[ProtocolViolation] = []

        a_name = rule.before.event_name
        b_name = rule.after.event_name
        if a_name not in self.spec.events or b_name not in self.spec.events:
            return [ProtocolViolation(contract=contract_name, rule="hb", message=f"未知事件名: {a_name} 或 {b_name}")]

        a_events = event_index.get(a_name, [])
        b_events = event_index.get(b_name, [])

        # 按对象键分桶（第一版只取首个绑定值）
        bucket_a: Dict[str, List[Event]] = {}
        for e, bind in a_events:
            obj = next(iter(bind.values()), None)
            if obj:
                bucket_a.setdefault(obj, []).append(e)
        bucket_b: Dict[str, List[Event]] = {}
        for e, bind in b_events:
            obj = next(iter(bind.values()), None)
            if obj:
                bucket_b.setdefault(obj, []).append(e)

        for obj, as_ in bucket_a.items():
            bs = bucket_b.get(obj, [])
            if not bs:
                continue
            for a in as_:
                for b in bs:
                    if a == b:
                        continue
                    if not ccpg.happens_before(a, b):
                        outs.append(
                            ProtocolViolation(
                                contract=contract_name,
                                rule="hb",
                                message=f"缺少 HB：期望 {a_name} happens-before {b_name}（对象={obj}）",
                                trigger_event=b,
                                extra={
                                    "object": obj,
                                    "before": str(a.location),
                                    "after": str(b.location),
                                    "via_edge": rule.via_edge,
                                },
                            )
                        )

        return outs

