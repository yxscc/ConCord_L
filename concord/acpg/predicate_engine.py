"""
V4 Predicate Engine - 谓词求值引擎

提供清晰的谓词语义：
- may_reach(A, B): A 到 B 存在路径
- ordered(A, B): A↔B 存在偏序
- unordered(A, B): A↔B 无偏序
- cross_spawn(A, B): A/B 跨越 SPAWN 边（不同执行上下文）
- joined(A, B): A/B 之间存在 SYNC_BARRIER
- may_concurrent(A, B): 可能并发 = unordered + cross_spawn + not joined
"""

from __future__ import annotations

from collections import deque
from dataclasses import dataclass
from typing import Dict, List, Optional, Set, Tuple, TYPE_CHECKING

from concord.cpg.cpg import CPG
from concord.cpg.node import Node
from concord.cpg.edge import EdgeType
from concord.acpg.acpg_graph import ACPG

if TYPE_CHECKING:
    pass


@dataclass
class PredicateResult:
    """谓词求值结果"""
    satisfied: bool
    path: Optional[List[str]] = None
    info: Dict[str, object] = None

    def __post_init__(self):
        if self.info is None:
            self.info = {}


class V4PredicateEngine:
    """
    谓词求值引擎
    
    设计原则：
    1. may 语义：静态分析判断的是"可能性"
    2. 分离可达性和并发性：可达性是图性质，并发性需要执行上下文
    3. 面向缺陷模式：谓词直接服务于 UAF、Race 等检测场景
    """

    def __init__(self, cpg: CPG):
        self.cpg = cpg
        self.acpg = ACPG(cpg)
        
        # 索引结构
        self._spawn_targets: Set[str] = set()  # SPAWN 边目标函数
        self._spawn_sources: Dict[str, Set[str]] = {}  # 函数 -> 其 SPAWN 来源节点
        self._sync_pairs: Set[Tuple[str, str]] = set()  # SYNC_BARRIER 连接的节点对
        self._sync_dst_to_srcs: Dict[str, Set[str]] = {}  # sync_dst -> {sync_src}
        self._func_to_nodes: Dict[str, List[Node]] = {}  # 函数 -> 节点列表
        self._func_spawn_reachable: Dict[str, Set[str]] = {}  # 函数 -> 可达的 SPAWN 目标函数
        
        # 缓存
        self._reach_cache: Dict[Tuple[str, str], bool] = {}
        self._reachable_no_spawn_cache: Dict[Tuple[str, str], bool] = {}
        self._reverse_sync_dst_cache: Dict[str, Set[str]] = {}
        self._cross_spawn_cache: Dict[Tuple[str, str], Tuple[bool, Dict[str, object]]] = {}
        self._joined_cache: Dict[Tuple[str, str], Tuple[bool, Dict[str, object]]] = {}
        self._may_concurrent_cache: Dict[Tuple[str, str], Tuple[bool, Dict[str, object]]] = {}
        
        # 构建索引
        self._build_index()

    def _build_index(self):
        """构建拓扑索引"""
        for node in self.cpg.get_all_nodes():
            # 索引函数节点
            fn = self._node_function(node)
            if fn:
                self._func_to_nodes.setdefault(fn, []).append(node)
            
            # 索引边
            for edge in node.get_out_edges():
                edge_type = self._edge_type_str(edge.edge_type)
                
                if edge_type == "SPAWN" and edge.to_node:
                    target_fn = self._node_function(edge.to_node)
                    if target_fn:
                        self._spawn_targets.add(target_fn)
                        self._spawn_sources.setdefault(target_fn, set()).add(node.id)
                
                elif edge_type == "SYNC_BARRIER" and edge.to_node:
                    self._sync_pairs.add((node.id, edge.to_node.id))
                    self._sync_dst_to_srcs.setdefault(edge.to_node.id, set()).add(node.id)
        self._precompute_func_spawn_reachability()

    def _precompute_func_spawn_reachability(self):
        """
        预计算函数级可达的 SPAWN 目标集合。

        用于并发谓词的快速剪枝，不改变原有语义，仅用于尽早排除
        “同函数”与“双方均非 SPAWN 目标函数”的情况。
        """
        func_graph: Dict[str, Set[str]] = {}

        for fn, nodes in self._func_to_nodes.items():
            if not fn:
                continue
            neighbors = func_graph.setdefault(fn, set())
            for node in nodes:
                for edge in node.get_out_edges():
                    if not edge.to_node:
                        continue
                    edge_type = self._edge_type_str(edge.edge_type)
                    if edge_type not in ("CG", "SPAWN"):
                        continue
                    target_fn = self._node_function(edge.to_node)
                    if target_fn:
                        neighbors.add(target_fn)

        self._func_spawn_reachable = {}
        for fn in func_graph:
            reachable: Set[str] = set()
            visited: Set[str] = set()
            queue: deque = deque([fn])
            while queue:
                cur = queue.popleft()
                if cur in visited:
                    continue
                visited.add(cur)
                if cur in self._spawn_targets and cur != fn:
                    reachable.add(cur)
                for nxt in func_graph.get(cur, set()):
                    if nxt not in visited:
                        queue.append(nxt)
            self._func_spawn_reachable[fn] = reachable

    def _edge_type_str(self, edge_type) -> str:
        """获取边类型字符串"""
        if isinstance(edge_type, EdgeType):
            return edge_type.name.upper()
        return str(edge_type).upper()

    def _node_function(self, node: Optional[Node]) -> str:
        """获取节点所属函数"""
        if not node:
            return ""
        props = node.properties or {}
        # 支持多种属性名：functionName, function, functionDefName
        return (props.get("functionName") or props.get("function") or props.get("functionDefName") or "")

    # ========== 基础可达性谓词 ==========

    def may_reach(self, a: Node, b: Node) -> PredicateResult:
        """
        检查是否存在从 a 到 b 的路径。
        
        语义：在 ACPG 上（CFG + CG + SPAWN + SYNC_BARRIER）存在一条从 a 到 b 的路径。
        这表示 a "可能" 在 b 之前执行。
        """
        if a.id == b.id:
            return PredicateResult(satisfied=True, path=[a.id])
        
        # 检查缓存
        cache_key = (a.id, b.id)
        if cache_key in self._reach_cache:
            return PredicateResult(satisfied=self._reach_cache[cache_key])
        
        # BFS 搜索
        edge_types = (EdgeType.CFG, EdgeType.CG, EdgeType.SPAWN, EdgeType.SYNC_BARRIER)
        path = self.acpg.bfs_path([a], {b.id}, edge_types=edge_types)
        
        ok = path is not None
        self._reach_cache[cache_key] = ok
        
        return PredicateResult(satisfied=ok, path=path)

    # ========== 顺序关系谓词 ==========

    def ordered(self, a: Node, b: Node) -> PredicateResult:
        """
        检查 a 和 b 之间是否存在偏序关系（任一方向可达）。
        
        语义：ordered(a, b) = may_reach(a, b) OR may_reach(b, a)
        """
        if a.id == b.id:
            return PredicateResult(satisfied=True, path=[a.id])
        
        result_ab = self.may_reach(a, b)
        if result_ab.satisfied:
            return PredicateResult(
                satisfied=True,
                path=result_ab.path,
                info={"direction": "a_to_b"}
            )
        
        result_ba = self.may_reach(b, a)
        if result_ba.satisfied:
            return PredicateResult(
                satisfied=True,
                path=result_ba.path,
                info={"direction": "b_to_a"}
            )
        
        return PredicateResult(satisfied=False)

    def unordered(self, a: Node, b: Node) -> PredicateResult:
        """
        检查 a 和 b 之间是否没有偏序关系。
        
        语义：unordered(a, b) = NOT ordered(a, b)
        """
        result = self.ordered(a, b)
        return PredicateResult(
            satisfied=not result.satisfied,
            info={"ordered_result": result.info}
        )

    # ========== 上下文谓词 ==========

    def cross_spawn(self, a: Node, b: Node) -> PredicateResult:
        """
        判断 a 和 b 是否跨越 SPAWN 边（在不同的异步执行上下文）。
        
        条件（满足任一即为 True）：
        1. a 和 b 在不同函数，且至少一个函数是 SPAWN 目标
        2. 存在从某个节点出发的 SPAWN 边，使得 a 和 b 分别在不同分支
        """
        cache_key = (a.id, b.id)
        cached = self._cross_spawn_cache.get(cache_key)
        if cached is not None:
            ok, info = cached
            return PredicateResult(satisfied=ok, info=dict(info))

        a_fn = self._node_function(a)
        b_fn = self._node_function(b)
        
        # 条件1：不同函数，至少一个是 SPAWN 目标
        if a_fn and b_fn and a_fn != b_fn:
            a_in_spawn = a_fn in self._spawn_targets
            b_in_spawn = b_fn in self._spawn_targets
            if a_in_spawn or b_in_spawn:
                info = {
                    "reason": "different_functions_with_spawn_target",
                    "a_function": a_fn,
                    "b_function": b_fn,
                    "a_is_spawn_target": a_in_spawn,
                    "b_is_spawn_target": b_in_spawn,
                }
                self._cross_spawn_cache[cache_key] = (True, dict(info))
                return PredicateResult(satisfied=True, info=info)
        
        # 条件2：检查是否通过 SPAWN 边分叉
        # a 在某个 SPAWN 目标函数中，b 在 SPAWN 源的后续路径中
        if a_fn in self._spawn_targets:
            spawn_sources = self._spawn_sources.get(a_fn, set())
            for src_id in spawn_sources:
                src_node = self.cpg.find_node(src_id)
                if src_node:
                    # 检查 b 是否在 src_node 之后的路径上（不经过 SPAWN 边）
                    if self._reachable_without_spawn(src_node, b):
                        info = {
                            "reason": "spawn_fork_detected",
                            "spawn_source": src_id,
                            "a_in_spawn_target": a_fn,
                        }
                        self._cross_spawn_cache[cache_key] = (True, dict(info))
                        return PredicateResult(satisfied=True, info=info)
        
        # 对称检查
        if b_fn in self._spawn_targets:
            spawn_sources = self._spawn_sources.get(b_fn, set())
            for src_id in spawn_sources:
                src_node = self.cpg.find_node(src_id)
                if src_node:
                    if self._reachable_without_spawn(src_node, a):
                        info = {
                            "reason": "spawn_fork_detected",
                            "spawn_source": src_id,
                            "b_in_spawn_target": b_fn,
                        }
                        self._cross_spawn_cache[cache_key] = (True, dict(info))
                        return PredicateResult(satisfied=True, info=info)
        
        info = {"reason": "same_context"}
        self._cross_spawn_cache[cache_key] = (False, dict(info))
        return PredicateResult(satisfied=False, info=info)

    def _reachable_without_spawn(self, src: Node, target: Node) -> bool:
        """检查从 src 到 target 是否存在不经过 SPAWN 边的路径"""
        cache_key = (src.id, target.id)
        cached = self._reachable_no_spawn_cache.get(cache_key)
        if cached is not None:
            return cached
        edge_types = (EdgeType.CFG, EdgeType.CG, EdgeType.SYNC_BARRIER)
        path = self.acpg.bfs_path([src], {target.id}, edge_types=edge_types)
        ok = path is not None
        self._reachable_no_spawn_cache[cache_key] = ok
        return ok

    def joined(self, a: Node, b: Node) -> PredicateResult:
        """
        检查 a 和 b 之间是否存在 SYNC_BARRIER 边。
        
        语义：a 的执行上下文在某个同步点与 b 的上下文汇合。
        """
        cache_key = (a.id, b.id)
        cached = self._joined_cache.get(cache_key)
        if cached is not None:
            ok, info = cached
            return PredicateResult(satisfied=ok, info=dict(info))

        # 直接检查
        if (a.id, b.id) in self._sync_pairs:
            info = {"type": "direct_sync", "from": a.id, "to": b.id}
            self._joined_cache[cache_key] = (True, dict(info))
            return PredicateResult(satisfied=True, info=info)

        # 先求"哪些 sync_dst 能到达 b"（按 b 缓存），避免每次全量扫描 sync pairs。
        reachable_sync_dsts = self._reachable_sync_dsts_to_target(b)
        if not reachable_sync_dsts:
            self._joined_cache[cache_key] = (False, {})
            return PredicateResult(satisfied=False)

        candidate_sync_srcs: Set[str] = set()
        for sync_dst in reachable_sync_dsts:
            candidate_sync_srcs.update(self._sync_dst_to_srcs.get(sync_dst, set()))
        if not candidate_sync_srcs:
            self._joined_cache[cache_key] = (False, {})
            return PredicateResult(satisfied=False)

        # 单次 BFS：检查 a 是否可达任意 sync_src（不经过 b）
        edge_types = (EdgeType.CFG, EdgeType.CG, EdgeType.SPAWN)
        path_to_sync_src = self.acpg.bfs_path(
            [a], candidate_sync_srcs, edge_types=edge_types, stop_nodes={b.id}
        )
        if path_to_sync_src is not None:
            matched_sync_src = path_to_sync_src[-1] if path_to_sync_src else ""
            matched_sync_dst = ""
            for dst, srcs in self._sync_dst_to_srcs.items():
                if matched_sync_src in srcs and dst in reachable_sync_dsts:
                    matched_sync_dst = dst
                    break
            info = {
                "type": "indirect_sync",
                "sync_edge": (matched_sync_src, matched_sync_dst) if matched_sync_dst else (matched_sync_src, ""),
            }
            self._joined_cache[cache_key] = (True, dict(info))
            return PredicateResult(satisfied=True, info=info)
        
        self._joined_cache[cache_key] = (False, {})
        return PredicateResult(satisfied=False)

    def _reachable_sync_dsts_to_target(self, target: Node) -> Set[str]:
        """
        反向遍历 (CFG/CG/SPAWN)：
        返回所有能到达 target 的 sync_dst 节点 ID 集合。
        """
        cached = self._reverse_sync_dst_cache.get(target.id)
        if cached is not None:
            return set(cached)

        if not self._sync_dst_to_srcs:
            self._reverse_sync_dst_cache[target.id] = set()
            return set()

        allowed_edge_types = {"CFG", "CG", "SPAWN"}
        visited: Set[str] = set()
        queue: deque = deque([target])
        reachable_sync_dsts: Set[str] = set()

        while queue:
            node = queue.popleft()
            if node.id in visited:
                continue
            visited.add(node.id)

            if node.id in self._sync_dst_to_srcs:
                reachable_sync_dsts.add(node.id)

            for edge in node.get_in_edges():
                if not edge.from_node:
                    continue
                edge_type = self._edge_type_str(edge.edge_type)
                if edge_type not in allowed_edge_types:
                    continue
                if edge.from_node.id not in visited:
                    queue.append(edge.from_node)

        self._reverse_sync_dst_cache[target.id] = set(reachable_sync_dsts)
        return reachable_sync_dsts

    def same_context(self, a: Node, b: Node) -> PredicateResult:
        """
        判断 a 和 b 是否在同一执行上下文。
        
        语义：NOT cross_spawn(a, b)
        """
        result = self.cross_spawn(a, b)
        return PredicateResult(
            satisfied=not result.satisfied,
            info=result.info
        )

    # ========== 并发性谓词 ==========

    def may_concurrent(self, a: Node, b: Node) -> PredicateResult:
        """
        判断 a 和 b 是否可能并发执行。
        
        条件（必须同时满足）：
        1. 跨越 SPAWN 边：cross_spawn(a, b) = True
        2. 没有 JOIN 同步：NOT joined(a, b) AND NOT joined(b, a)
        
        语义解释：
        - 对于跨 SPAWN 边的情况，即使图上存在路径，也可能并发执行
        - 因为 SPAWN 表示异步执行（如 timer callback, workqueue 等）
        - 只有 JOIN (如 del_timer_sync) 才能确保同步
        
        注意：这与原来的 unordered 要求不同，因为：
        - 图上的路径可能跨越 SPAWN 边，但实际执行是异步的
        - 例如：add_timer -> callback 有 SPAWN 边，但 callback 与 remove 是并发的
        """
        cache_key = (a.id, b.id)
        cached = self._may_concurrent_cache.get(cache_key)
        if cached is not None:
            ok, info = cached
            return PredicateResult(satisfied=ok, info=dict(info))

        # 快速路径 1：同一函数内节点不可能并发
        a_fn = self._node_function(a)
        b_fn = self._node_function(b)
        if a_fn and b_fn and a_fn == b_fn:
            info = {"reason": "same_function", "function": a_fn}
            self._may_concurrent_cache[cache_key] = (False, dict(info))
            return PredicateResult(satisfied=False, info=info)

        # 快速路径 2：双方都不在 SPAWN 目标函数中，不可能满足 cross_spawn
        if a_fn and b_fn:
            a_in_spawn = a_fn in self._spawn_targets
            b_in_spawn = b_fn in self._spawn_targets
            if not a_in_spawn and not b_in_spawn:
                info = {
                    "reason": "neither_in_spawn_context",
                    "a_function": a_fn,
                    "b_function": b_fn,
                    "a_spawn_reachable": sorted(self._func_spawn_reachable.get(a_fn, set())),
                    "b_spawn_reachable": sorted(self._func_spawn_reachable.get(b_fn, set())),
                }
                self._may_concurrent_cache[cache_key] = (False, dict(info))
                return PredicateResult(satisfied=False, info=info)

        # 首先检查是否跨 SPAWN（必要条件）
        cross_result = self.cross_spawn(a, b)
        if not cross_result.satisfied:
            # 如果不跨 SPAWN，则需要检查是否 unordered
            ordered_result = self.ordered(a, b)
            if ordered_result.satisfied:
                info = {
                    "reason": "same_context_and_ordered",
                    "ordered_info": ordered_result.info,
                }
                self._may_concurrent_cache[cache_key] = (False, dict(info))
                return PredicateResult(satisfied=False, info=info)
            # 不跨 SPAWN 且 unordered - 可能是不相关的代码
            info = {
                "reason": "same_context",
                "cross_spawn_info": cross_result.info,
            }
            self._may_concurrent_cache[cache_key] = (False, dict(info))
            return PredicateResult(satisfied=False, info=info)
        
        # 跨 SPAWN 边，检查是否有 JOIN 同步
        joined_ab = self.joined(a, b)
        joined_ba = self.joined(b, a)
        if joined_ab.satisfied or joined_ba.satisfied:
            info = {
                "reason": "joined",
                "joined_ab": joined_ab.info,
                "joined_ba": joined_ba.info,
            }
            self._may_concurrent_cache[cache_key] = (False, dict(info))
            return PredicateResult(satisfied=False, info=info)
        
        info = {
            "unordered": True,
            "cross_spawn": cross_result.info,
            "not_joined": True,
        }
        self._may_concurrent_cache[cache_key] = (True, dict(info))
        return PredicateResult(satisfied=True, info=info)

    # ========== 状态检查谓词 ==========

    def state_checked(self, event: Node, state_pattern: str) -> PredicateResult:
        """
        检查在 event 之前是否存在对特定状态的检查。
        
        用于检测如下模式的保护：
        - if (dev->reg_state == NETREG_UNREGISTERED) return;
        - if (!netif_device_present(dev)) return;
        
        参数：
        - event: 需要被保护的事件节点
        - state_pattern: 状态检查模式（支持简单字符串匹配）
        
        返回：
        - satisfied=True: 找到状态检查且在 event 之前
        - satisfied=False: 未找到状态检查或不在 event 之前
        """
        event_fn = self._node_function(event)
        if not event_fn:
            return PredicateResult(
                satisfied=False,
                info={"reason": "no_function_context"}
            )
        
        # 在同函数内查找状态检查节点
        fn_nodes = self._func_to_nodes.get(event_fn, [])
        state_check_nodes: List[Node] = []
        
        for node in fn_nodes:
            code = self._node_code(node)
            if not code:
                continue
            # 检查代码是否包含状态模式
            if self._matches_state_pattern(code, state_pattern):
                state_check_nodes.append(node)
        
        if not state_check_nodes:
            return PredicateResult(
                satisfied=False,
                info={
                    "reason": "no_state_check_found",
                    "pattern": state_pattern,
                    "function": event_fn
                }
            )
        
        # 检查是否有状态检查在 event 之前（CFG 支配）
        for check_node in state_check_nodes:
            if self._cfg_dominates(check_node, event, event_fn):
                return PredicateResult(
                    satisfied=True,
                    info={
                        "state_check_node": check_node.id,
                        "pattern": state_pattern,
                        "check_code": self._node_code(check_node)[:100] if self._node_code(check_node) else ""
                    }
                )
        
        return PredicateResult(
            satisfied=False,
            info={
                "reason": "state_check_not_dominating",
                "pattern": state_pattern,
                "found_checks": [n.id for n in state_check_nodes]
            }
        )

    def _node_code(self, node: Node) -> str:
        """获取节点的代码内容"""
        if not node:
            return ""
        props = node.properties or {}
        return props.get("code", "") or props.get("CODE", "") or ""

    def _matches_state_pattern(self, code: str, pattern: str) -> bool:
        """
        检查代码是否匹配状态模式。
        
        支持的模式：
        - 简单字符串：直接包含检查
        - 函数调用：如 netif_device_present
        - 字段访问：如 reg_state
        """
        if not code or not pattern:
            return False
        
        # 规范化代码（去除多余空白）
        code_normalized = " ".join(code.split())
        
        # 直接包含
        if pattern in code_normalized:
            return True
        
        # 支持常见的状态检查模式
        state_check_patterns = [
            # 设备注册状态
            ("reg_state", ["reg_state", "NETREG_UNREGISTERED", "NETREG_REGISTERED"]),
            ("netif_device_present", ["netif_device_present"]),
            ("netif_running", ["netif_running"]),
            # RCU 状态
            ("rcu_read_lock", ["rcu_read_lock", "rcu_read_unlock"]),
            # 引用计数
            ("refcount", ["refcount_read", "atomic_read", "kref_read"]),
        ]
        
        for key, variants in state_check_patterns:
            if pattern == key:
                for variant in variants:
                    if variant in code_normalized:
                        return True
        
        return False

    def _cfg_dominates(self, dominator: Node, dominated: Node, fn_name: str) -> bool:
        """
        检查 dominator 是否在 CFG 中支配 dominated。
        
        即：从函数入口到 dominated 的所有路径都必须经过 dominator。
        
        简化实现：检查是否存在从 dominator 到 dominated 的 CFG 路径，
        且不存在绕过 dominator 到达 dominated 的路径。
        """
        if dominator.id == dominated.id:
            return True
        
        # 获取函数入口
        fn_nodes = self._func_to_nodes.get(fn_name, [])
        if not fn_nodes:
            return False
        
        # 找到可能的入口节点（没有 CFG 入边的节点）
        entry_candidates: List[Node] = []
        for node in fn_nodes:
            has_cfg_in = False
            for edge in node.get_in_edges():
                edge_type = self._edge_type_str(edge.edge_type)
                if edge_type == "CFG":
                    src_fn = self._node_function(edge.from_node)
                    if src_fn == fn_name:
                        has_cfg_in = True
                        break
            if not has_cfg_in:
                entry_candidates.append(node)
        
        if not entry_candidates:
            # 如果没有明确入口，使用第一个节点
            entry_candidates = [fn_nodes[0]] if fn_nodes else []
        
        # 检查是否存在绕过 dominator 到达 dominated 的路径
        for entry in entry_candidates:
            if self._cfg_reachable_without(entry, dominated, dominator, fn_name):
                return False
        
        # 检查 dominator 到 dominated 是否可达
        return self._cfg_reachable_in_func(dominator, dominated, fn_name)

    def _cfg_reachable_without(self, start: Node, target: Node, avoid: Node, fn_name: str) -> bool:
        """
        检查从 start 到 target 是否存在不经过 avoid 的 CFG 路径。
        """
        if start.id == target.id:
            return True
        if start.id == avoid.id:
            return False
        
        visited: Set[str] = {avoid.id}  # 将 avoid 标记为已访问以避开它
        queue: deque = deque([start])
        
        while queue:
            node = queue.popleft()
            if node.id in visited:
                continue
            visited.add(node.id)
            
            if node.id == target.id:
                return True
            
            for edge in node.get_out_edges():
                edge_type = self._edge_type_str(edge.edge_type)
                if edge_type == "CFG" and edge.to_node:
                    if self._node_function(edge.to_node) == fn_name:
                        if edge.to_node.id not in visited:
                            queue.append(edge.to_node)
        
        return False

    def _cfg_reachable_in_func(self, start: Node, target: Node, fn_name: str) -> bool:
        """
        检查在同一函数内从 start 到 target 是否存在 CFG 路径。
        """
        if start.id == target.id:
            return True
        
        visited: Set[str] = set()
        queue: deque = deque([start])
        
        while queue:
            node = queue.popleft()
            if node.id in visited:
                continue
            visited.add(node.id)
            
            if node.id == target.id:
                return True
            
            for edge in node.get_out_edges():
                edge_type = self._edge_type_str(edge.edge_type)
                if edge_type == "CFG" and edge.to_node:
                    if self._node_function(edge.to_node) == fn_name:
                        if edge.to_node.id not in visited:
                            queue.append(edge.to_node)
        
        return False

    # ========== 辅助方法 ==========

    def get_spawn_targets(self) -> Set[str]:
        """获取所有 SPAWN 目标函数"""
        return self._spawn_targets.copy()

    def is_spawn_target(self, fn: str) -> bool:
        """判断函数是否是 SPAWN 目标"""
        return fn in self._spawn_targets


# ========== 便捷函数 ==========

def evaluate_predicate(
    cpg: CPG,
    pred_name: str,
    a: Node,
    b: Node = None,
    **kwargs
) -> PredicateResult:
    """
    便捷函数：求值单个谓词
    
    参数：
    - cpg: CPG 图
    - pred_name: 谓词名称
    - a: 第一个节点
    - b: 第二个节点（对于二元谓词）
    - kwargs: 额外参数（如 state_checked 的 state_pattern）
    """
    engine = V4PredicateEngine(cpg)
    
    # 二元谓词
    binary_pred_map = {
        "may_reach": engine.may_reach,
        "happens_before": engine.may_reach,
        "happens_after": lambda x, y: engine.may_reach(y, x),
        "ordered": engine.ordered,
        "unordered": engine.unordered,
        "cross_spawn": engine.cross_spawn,
        "same_context": engine.same_context,
        "joined": engine.joined,
        "may_concurrent": engine.may_concurrent,
        "is_concurrent": engine.may_concurrent,  # 兼容旧名称
    }
    
    # 特殊谓词（需要额外参数）
    if pred_name == "state_checked":
        state_pattern = kwargs.get("state_pattern", "")
        return engine.state_checked(a, state_pattern)
    
    func = binary_pred_map.get(pred_name)
    if func is None:
        return PredicateResult(satisfied=False, info={"error": f"unknown predicate: {pred_name}"})
    
    if b is None:
        return PredicateResult(satisfied=False, info={"error": f"predicate {pred_name} requires two nodes"})
    
    return func(a, b)
