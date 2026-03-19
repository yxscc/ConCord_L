"""
Lock Dependency Graph (LDG) - 锁依赖图

用于高效检测死锁风险：
1. 构建锁依赖图：lock(A) -> lock(B) 表示在某条路径上先获取 A 再获取 B
2. 检测环：如果存在 A -> B 和 B -> A 的边，且两条路径可能并发，则存在死锁风险

复杂度优化：
- 原始方法：O(n⁴) 其中 n 是锁操作数量
- LDG 方法：O(V + E) 其中 V 是锁数量，E 是依赖边数量

典型场景：
- 186 个 mutex_lock 调用，原始方法需要 ~70K 次 BFS
- LDG 方法只需要一次图遍历 + 环检测
"""

from __future__ import annotations

from collections import defaultdict, deque
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Set, Tuple, Iterator, TYPE_CHECKING

if TYPE_CHECKING:
    from concord.cpg.cpg import CPG
    from concord.cpg.node import Node
    from concord.cpg.edge import EdgeType
    from concord.acpg.v4_checker import EventInstance


@dataclass
class LockAcquisition:
    """锁获取事件"""
    node_id: str
    lock_obj: str  # 锁对象标识（归一化后）
    function: str  # 所在函数
    file: str
    line: int
    lock_type: str = "mutex"  # mutex, spinlock, rwsem, 或 DSL 事件名
    event_name: str = ""  # DSL 中定义的事件名（可选）


@dataclass
class LockDependencyEdge:
    """锁依赖边：在某条路径上，先获取 from_lock 再获取 to_lock"""
    from_lock: str
    to_lock: str
    from_node_id: str
    to_node_id: str
    function: str  # 发生依赖的函数
    path_context: str = ""  # 可选：路径上下文信息


@dataclass
class DeadlockCandidate:
    """死锁候选：两条路径形成的潜在死锁"""
    lock_a: str
    lock_b: str
    path_ab: LockDependencyEdge  # A -> B 的依赖
    path_ba: LockDependencyEdge  # B -> A 的依赖
    concurrent: bool = False  # 两条路径是否可能并发
    info: Dict[str, object] = field(default_factory=dict)


class LockDependencyGraph:
    """
    锁依赖图
    
    构建方式：
    1. 收集所有锁获取事件
    2. 在同一函数内，检测 lock(A) -> lock(B) 的 CFG 路径
    3. 构建依赖图
    
    检测方式：
    1. 在依赖图上检测长度为 2 的环（A -> B -> A）
    2. 检查形成环的两条路径是否可能并发执行
    """
    
    def __init__(self, cpg: 'CPG'):
        self.cpg = cpg
        
        # 锁依赖图：lock_obj -> {依赖的 lock_obj: [边列表]}
        self._edges: Dict[str, Dict[str, List[LockDependencyEdge]]] = defaultdict(lambda: defaultdict(list))
        
        # 锁获取事件索引
        self._lock_acquisitions: Dict[str, List[LockAcquisition]] = defaultdict(list)  # lock_obj -> [acquisitions]
        self._node_to_lock: Dict[str, LockAcquisition] = {}  # node_id -> acquisition
        
        # 函数内的锁获取序列
        self._func_lock_sequence: Dict[str, List[LockAcquisition]] = defaultdict(list)
        
        # 缓存
        self._cfg_reachable_cache: Dict[Tuple[str, str], bool] = {}
        
    def add_lock_acquisition(self, acq: LockAcquisition):
        """添加锁获取事件"""
        self._lock_acquisitions[acq.lock_obj].append(acq)
        self._node_to_lock[acq.node_id] = acq
        self._func_lock_sequence[acq.function].append(acq)
    
    def add_lock_acquisitions_from_events(
        self,
        events: Dict[str, List['EventInstance']],
        lock_event_names: List[str],
        lock_var_name: str = "$lock",
    ):
        """
        从事件实例中添加锁获取事件
        
        参数：
        - events: 事件名 -> 事件实例列表
        - lock_event_names: 锁获取事件的名称列表（如 ["Lock1First", "Lock2First"]）
        - lock_var_name: 锁对象的绑定变量名（如 "$lock1"）
        """
        for event_name in lock_event_names:
            for inst in events.get(event_name, []):
                # 从 binding 中提取锁对象
                lock_obj = None
                for key, val in inst.user_binding.items():
                    if key.startswith("$lock") or key == lock_var_name:
                        lock_obj = val
                        break
                
                if not lock_obj:
                    # 如果没有显式绑定，使用 node_id 作为锁标识
                    lock_obj = f"lock@{inst.node_id}"
                
                acq = LockAcquisition(
                    node_id=inst.node_id,
                    lock_obj=lock_obj,
                    function=inst.function,
                    file=inst.file,
                    line=inst.line,
                )
                self.add_lock_acquisition(acq)
    
    def build_dependencies_intra_function(self):
        """
        构建函数内的锁依赖关系
        
        对于同一函数内的锁获取序列 [A, B, C, ...]，
        如果 CFG 上存在 A -> B 的路径，则添加依赖边 A.lock -> B.lock
        """
        for func, acquisitions in self._func_lock_sequence.items():
            if len(acquisitions) < 2:
                continue
            
            # 检查所有锁对之间的 CFG 可达性
            for i, acq_a in enumerate(acquisitions):
                for acq_b in acquisitions[i+1:]:
                    if acq_a.lock_obj == acq_b.lock_obj:
                        continue  # 同一把锁，跳过
                    
                    # 检查 A -> B 的 CFG 可达性
                    if self._cfg_reachable(acq_a.node_id, acq_b.node_id, func):
                        edge = LockDependencyEdge(
                            from_lock=acq_a.lock_obj,
                            to_lock=acq_b.lock_obj,
                            from_node_id=acq_a.node_id,
                            to_node_id=acq_b.node_id,
                            function=func,
                        )
                        self._edges[acq_a.lock_obj][acq_b.lock_obj].append(edge)
    
    def build_dependencies_cross_function(self, call_graph_edges: List[Tuple[str, str]]):
        """
        构建跨函数的锁依赖关系（通过调用图）
        
        如果函数 F 中 lock(A) 后调用 G，G 中有 lock(B)，
        则添加依赖边 A -> B
        """
        # TODO: 实现跨函数依赖分析
        pass
    
    def _cfg_reachable(self, from_node_id: str, to_node_id: str, func: str) -> bool:
        """检查在同一函数内从 from_node 到 to_node 是否存在 CFG 路径"""
        cache_key = (from_node_id, to_node_id)
        if cache_key in self._cfg_reachable_cache:
            return self._cfg_reachable_cache[cache_key]
        
        from_node = self.cpg.find_node(from_node_id)
        to_node = self.cpg.find_node(to_node_id)
        if not from_node or not to_node:
            self._cfg_reachable_cache[cache_key] = False
            return False
        
        # BFS 在同一函数内搜索
        visited: Set[str] = set()
        queue: deque = deque([from_node])
        
        while queue:
            node = queue.popleft()
            if node.id in visited:
                continue
            visited.add(node.id)
            
            if node.id == to_node_id:
                self._cfg_reachable_cache[cache_key] = True
                return True
            
            for edge in node.get_out_edges():
                edge_type = str(edge.edge_type).upper()
                if "CFG" not in edge_type:
                    continue
                if edge.to_node and edge.to_node.id not in visited:
                    # 检查是否还在同一函数内
                    to_func = self._node_function(edge.to_node)
                    if to_func == func or not to_func:
                        queue.append(edge.to_node)
        
        self._cfg_reachable_cache[cache_key] = False
        return False
    
    def _node_function(self, node: 'Node') -> str:
        """获取节点所属函数"""
        if not node:
            return ""
        props = node.properties or {}
        return props.get("functionName") or props.get("function") or props.get("functionDefName") or ""
    
    def find_deadlock_cycles(self) -> List[DeadlockCandidate]:
        """
        检测死锁环
        
        查找所有 A -> B 和 B -> A 的边对，这表示潜在的死锁风险
        """
        candidates: List[DeadlockCandidate] = []
        seen_pairs: Set[Tuple[str, str]] = set()
        
        for lock_a, deps in self._edges.items():
            for lock_b, edges_ab in deps.items():
                if not edges_ab:
                    continue
                
                # 检查是否存在反向边 B -> A
                edges_ba = self._edges.get(lock_b, {}).get(lock_a, [])
                if not edges_ba:
                    continue
                
                # 避免重复报告 (A, B) 和 (B, A)
                pair_key = tuple(sorted([lock_a, lock_b]))
                if pair_key in seen_pairs:
                    continue
                seen_pairs.add(pair_key)
                
                # 找到死锁候选
                for edge_ab in edges_ab:
                    for edge_ba in edges_ba:
                        # 检查两条路径是否在不同函数（可能并发）
                        concurrent = edge_ab.function != edge_ba.function
                        
                        candidate = DeadlockCandidate(
                            lock_a=lock_a,
                            lock_b=lock_b,
                            path_ab=edge_ab,
                            path_ba=edge_ba,
                            concurrent=concurrent,
                            info={
                                "ab_function": edge_ab.function,
                                "ba_function": edge_ba.function,
                            }
                        )
                        candidates.append(candidate)
        
        return candidates
    
    def find_deadlock_cycles_with_concurrency_check(
        self,
        concurrency_checker: callable,
    ) -> List[DeadlockCandidate]:
        """
        检测死锁环，并使用外部并发检查器验证
        
        参数：
        - concurrency_checker: 函数 (node_id_a, node_id_b) -> bool
          返回 True 表示两个节点可能并发执行
        """
        candidates = self.find_deadlock_cycles()
        
        # 过滤：只保留可能并发的候选
        verified: List[DeadlockCandidate] = []
        for c in candidates:
            # 检查 AB 路径的第一个锁和 BA 路径的第一个锁是否可能并发
            if concurrency_checker(c.path_ab.from_node_id, c.path_ba.from_node_id):
                c.concurrent = True
                verified.append(c)
        
        return verified
    
    def get_stats(self) -> Dict[str, int]:
        """获取统计信息"""
        total_edges = sum(
            len(edges)
            for deps in self._edges.values()
            for edges in deps.values()
        )
        return {
            "lock_objects": len(self._lock_acquisitions),
            "lock_acquisitions": sum(len(acqs) for acqs in self._lock_acquisitions.values()),
            "dependency_edges": total_edges,
            "functions_with_locks": len(self._func_lock_sequence),
        }


def build_lock_dependency_graph_from_events(
    cpg: 'CPG',
    events: Dict[str, List['EventInstance']],
    lock_event_pairs: List[Tuple[str, str]],  # [(first_lock_event, second_lock_event), ...]
) -> LockDependencyGraph:
    """
    从事件实例构建锁依赖图
    
    参数：
    - cpg: CPG 图
    - events: 事件名 -> 事件实例列表
    - lock_event_pairs: 锁事件对列表，每对表示 (第一个锁事件, 第二个锁事件)
    
    返回：
    - LockDependencyGraph 实例
    """
    ldg = LockDependencyGraph(cpg)
    
    # 收集所有锁获取事件
    all_lock_events = set()
    for first, second in lock_event_pairs:
        all_lock_events.add(first)
        all_lock_events.add(second)
    
    ldg.add_lock_acquisitions_from_events(events, list(all_lock_events))
    
    # 构建依赖关系
    ldg.build_dependencies_intra_function()
    
    return ldg
