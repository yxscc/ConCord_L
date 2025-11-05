"""
并发位置分析器

参考ConCodeQL的设计：
- 不使用全局HB图判定并发
- 对每对线程计算可能并发的位置集合
- 考虑fork-join的约束

核心思想：
- 对于兄弟线程：所有位置都可能并发
- 对于父子线程：只有fork和join之间的父线程代码与子线程并发
"""

from typing import Set, Tuple, Dict, Optional
from collections import deque
from .event import Event, Location
from .thread import Thread
from concord.cpg import Node, Edge


class ParallelAnalyzer:
    """并发位置分析器
    
    参考ConCodeQL ThreadCreationTree的computeParallelLocs实现
    """
    
    def __init__(self, ccpg):
        self.ccpg = ccpg
        # 缓存：(thread1_id, thread2_id) -> (set[Location], set[Location])
        self._parallel_locs_cache: Dict[Tuple[str, str], Tuple[Set[Location], Set[Location]]] = {}
    
    def may_events_happen_concurrently(self, e1: Event, e2: Event) -> bool:
        """判断两个事件是否可能并发
        
        核心改进：不使用全局HB图，而是基于位置的并发范围
        """
        # 基本检查
        if e1 == e2:
            return False
        
        if not e1.thread or not e2.thread:
            return False
        
        # 同一线程不能并发
        if e1.thread == e2.thread:
            return False
        
        # 获取两个线程的并发位置集合
        locs1, locs2 = self.get_parallel_locations(e1.thread, e2.thread)
        
        # 检查事件的位置是否在并发范围内
        return e1.location in locs1 and e2.location in locs2
    
    def get_parallel_locations(self, t1: Thread, t2: Thread) -> Tuple[Set[Location], Set[Location]]:
        """计算两个线程中可能并发的位置集合
        
        参考ConCodeQL的computeParallelLocs
        
        Returns:
            (t1的并发位置集合, t2的并发位置集合)
        """
        # 规范化线程对顺序
        cache_key = (t1.id, t2.id) if t1.id < t2.id else (t2.id, t1.id)
        
        # 检查缓存
        if cache_key in self._parallel_locs_cache:
            result = self._parallel_locs_cache[cache_key]
            # 根据调用顺序返回
            if cache_key == (t1.id, t2.id):
                return result
            else:
                return (result[1], result[0])
        
        # 计算并发位置
        locs1, locs2 = self._compute_parallel_locations(t1, t2)
        
        # 缓存结果
        self._parallel_locs_cache[cache_key] = (locs1, locs2)
        
        return locs1, locs2
    
    def _compute_parallel_locations(self, t1: Thread, t2: Thread) -> Tuple[Set[Location], Set[Location]]:
        """计算并发位置（核心算法）"""
        
        # 基本检查：线程是否可能并发
        if not self._may_threads_run_concurrently(t1, t2):
            return set(), set()
        
        # Case 1: 兄弟线程（同一父线程创建）
        if t1.is_sibling_of(t2):
            # 所有位置都可能并发
            return self._get_all_locations(t1), self._get_all_locations(t2)
        
        # Case 2: 祖先-后代关系
        parent, child = None, None
        if t1.is_ancestor_of(t2):
            parent, child = t1, t2
        elif t2.is_ancestor_of(t1):
            parent, child = t2, t1
        
        if parent and child:
            # 子线程：所有位置都可能并发
            child_locs = self._get_all_locations(child)
            
            # 父线程：只有fork和join之间的位置才能与子线程并发
            parent_concurrent_locs = self._compute_parent_concurrent_scope(parent, child)
            
            # 根据原始顺序返回
            if parent == t1:
                return parent_concurrent_locs, child_locs
            else:
                return child_locs, parent_concurrent_locs
        
        # Case 3: 无直接关系的线程（间接兄弟等）
        # 保守策略：所有位置都可能并发
        return self._get_all_locations(t1), self._get_all_locations(t2)
    
    def _compute_parent_concurrent_scope(self, parent: Thread, child: Thread) -> Set[Location]:
        """计算父线程中与子线程并发的位置范围
        
        关键逻辑（参考ConCodeQL第802-820行）：
        - concurrentScope = reachable_from_fork ∩ can_reach_join
        - 即：从fork可达 且 能到达join 的位置
        """
        if not child.fork_event:
            # 没有fork事件，无法确定并发范围
            return self._get_all_locations(parent)
        
        # 1. 从fork事件可达的所有父线程事件
        reachable_from_fork = self._get_reachable_events_forward(
            child.fork_event, parent
        )
        
        # 2. 如果有join，计算能到达join的事件
        if child.join_event:
            can_reach_join = self._get_reachable_events_backward(
                child.join_event, parent
            )
            
            # 3. 并发范围 = 交集
            concurrent_events = reachable_from_fork & can_reach_join
        else:
            # 没有join：fork之后的所有代码都可能并发
            concurrent_events = reachable_from_fork
        
        # 提取位置
        concurrent_locs = {e.location for e in concurrent_events}
        
        return concurrent_locs
    
    def _get_all_locations(self, thread: Thread) -> Set[Location]:
        """获取线程的所有位置"""
        return {e.location for e in thread.events}
    
    def _get_reachable_events_forward(self, start_event: Event, thread: Thread) -> Set[Event]:
        """从start_event出发，在thread内向前可达的所有事件"""
        if start_event.thread != thread:
            # start_event不在这个线程中，返回空
            return set()
        
        reachable = set()
        visited = set()
        queue = deque([start_event])
        
        while queue:
            current = queue.popleft()
            if current in visited:
                continue
            visited.add(current)
            
            # 只在同一线程内遍历
            if current.thread == thread:
                reachable.add(current)
                
                # 沿着程序顺序向后遍历（同线程内的后继事件）
                idx = thread.events.index(current) if current in thread.events else -1
                if idx >= 0 and idx + 1 < len(thread.events):
                    next_event = thread.events[idx + 1]
                    if next_event not in visited:
                        queue.append(next_event)
        
        return reachable
    
    def _get_reachable_events_backward(self, target_event: Event, thread: Thread) -> Set[Event]:
        """在thread内，能到达target_event的所有事件（反向可达）"""
        if target_event.thread != thread:
            return set()
        
        reachable = set()
        visited = set()
        queue = deque([target_event])
        
        while queue:
            current = queue.popleft()
            if current in visited:
                continue
            visited.add(current)
            
            # 只在同一线程内遍历
            if current.thread == thread:
                reachable.add(current)
                
                # 沿着程序顺序向前遍历
                idx = thread.events.index(current) if current in thread.events else -1
                if idx > 0:
                    prev_event = thread.events[idx - 1]
                    if prev_event not in visited:
                        queue.append(prev_event)
        
        return reachable
    
    def _may_threads_run_concurrently(self, t1: Thread, t2: Thread) -> bool:
        """判断两个线程是否可能并发运行（基本判定）"""
        if t1 == t2:
            return False
        
        # 检查join的HB约束
        # 参考ConCodeQL第505-516行
        if t1.is_sibling_of(t2):
            # 兄弟线程：检查是否有join-fork的先后关系
            parent = t1.parent
            if parent and t1.join_event and t2.fork_event:
                # 如果t1的join在t2的fork之前（在父线程的CFG中）
                # 则t1 HB t2，不能并发
                # 简化版本：假设都可能并发（保守）
                return True
            return True
        
        # 祖先-后代关系：可能并发
        if t1.is_ancestor_of(t2) or t2.is_ancestor_of(t1):
            return True
        
        # 其他情况：可能并发
        return True

