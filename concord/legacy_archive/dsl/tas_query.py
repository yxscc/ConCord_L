# -*- coding: utf-8 -*-
"""
TAS (Transactional Async Specification) 查询引擎

实现了 "Scope - Interference - Invariant" 的三段式查询模型。
"""

from typing import List, Dict, Optional
from collections import deque
import pdb # 引入调试器
from concord.ccpg import CCPG, Event
from concord.dsl.event_query import EventQuery, EventPattern
from concord.cpg.edge import EdgeType
from concord.cpg.node import Node

# Forward declaration for type hinting
class TasQueryBuilder:
    pass

class Violation:
    """
    代表一个被发现的原子性违规实例
    """
    def __init__(self, scope_start: 'Event', scope_end: 'Event', interference: 'Event'):
        self.scope_start = scope_start
        self.scope_end = scope_end
        self.interference = interference

    def __repr__(self) -> str:
        return (f"Violation(\n"
                f"  ScopeStart: {self.scope_start}\n"
                f"  Interference: {self.interference}\n"
                f"  ScopeEnd: {self.scope_end}\n"
                f")")

class TasQueryBuilder:
    """
    构建并执行一个 TAS 查询
    """
    def __init__(self, ccpg: CCPG):
        self.ccpg = ccpg
        self._scope_start_pattern: Optional[EventPattern] = None
        self._scope_end_pattern: Optional[EventPattern] = None
        self._interference_pattern: Optional[EventPattern] = None
        self._barrier_pattern: Optional[EventPattern] = None # 新增

    def scope(self, start_pattern: EventPattern, end_pattern: EventPattern) -> 'TasQueryBuilder':
        """
        第一步：定义原子事务的范围 (Scope)
        
        Args:
            start_pattern: 描述范围开始事件的模式
            end_pattern: 描述范围结束事件的模式
        
        Returns:
            self，用于链式调用
        """
        self._scope_start_pattern = start_pattern
        self._scope_end_pattern = end_pattern
        return self
        
    def interfered_by(self, interference_pattern: EventPattern) -> 'TasQueryBuilder':
        """
        第二步：定义构成干扰的事件模式 (Interference)
        
        Args:
            interference_pattern: 描述干扰事件的模式
        
        Returns:
            self，用于链式调用
        """
        self._interference_pattern = interference_pattern
        return self

    def require_barrier(self, barrier_pattern: EventPattern) -> 'TasQueryBuilder':
        """
        第三步 (可选): 定义一个必须存在的同步屏障 (Invariant)
        
        Args:
            barrier_pattern: 描述屏障事件的模式
        
        Returns:
            self，用于链式调用
        """
        self._barrier_pattern = barrier_pattern
        return self

    def _find_events_from_pattern(self, pattern: EventPattern) -> List['Event']:
        """
        根据 EventPattern 筛选出具体的 Event 实例
        """
        # 创建一个基础的 EventQuery
        query = EventQuery(self.ccpg)
        
        # 应用 pattern 中的所有过滤器
        if pattern.type:
            query = query.of_type(pattern.type)
        if pattern.target:
            query = query.with_target(pattern.target)
        if pattern.in_function:
            query = query.in_function(pattern.in_function)
        
        return query.all()

    def _definitely_before(self, e1: Event, e2: Event) -> bool:
        """判断 e1 是否明确发生在 e2 之前"""
        # 同线程，直接比较 order
        if e1.thread and e1.thread == e2.thread:
            return e1.order < e2.order
        # 不同线程，依赖 happens-before 关系
        return self.ccpg.happens_before(e1, e2)

    def find_violations(self) -> List[Violation]:
        """
        执行查询（v2.1-dev 重构版），找出所有原子性违规实例。
        算法基于事件级的 happens-before 和 per-thread order，而非节点级的图遍历。
        """
        if not all([self._scope_start_pattern, self._scope_end_pattern, self._interference_pattern]):
            raise ValueError("A TAS query must have a scope and an interference pattern defined.")
        
        print("Executing TAS Query (v2.1-dev engine)...")
        
        start_events = self._find_events_from_pattern(self._scope_start_pattern)
        end_events = self._find_events_from_pattern(self._scope_end_pattern)
        interference_events = self._find_events_from_pattern(self._interference_pattern)
        
        barrier_events = []
        if self._barrier_pattern:
            barrier_events = self._find_events_from_pattern(self._barrier_pattern)
            print(f"  - Invariant: Found {len(barrier_events)} potential barriers.")

        print(f"  - Found {len(start_events)} potential scope starts.")
        print(f"  - Found {len(end_events)} potential scope ends.")
        print(f"  - Found {len(interference_events)} potential interferences.")
        
        violations = []
        
        for s_start in start_events:
            # 1. 为每个 start 寻找匹配的 end
            candidate_ends = []
            for s_end in end_events:
                if s_start.target != s_end.target: continue
                if self._definitely_before(s_end, s_start): continue
                # 如果在同一线程，必须 s_end 在 s_start 之后
                if s_start.thread == s_end.thread and s_end.order < s_start.order: continue
                candidate_ends.append(s_end)

            if not candidate_ends: continue

            for s_end in candidate_ends:
                # 2. 筛选出可能落在 [start, end] 区间内的干扰
                potential_interferences = []
                for i_event in interference_events:
                    if s_start.target != i_event.target: continue
                    # 排除明确发生在 scope 之前或之后的干扰
                    if self._definitely_before(i_event, s_start): continue
                    if self._definitely_before(s_end, i_event): continue
                    potential_interferences.append(i_event)
                
                if not potential_interferences: continue

                # 3. 对每个潜在干扰，检查是否被屏障保护
                for i_event in potential_interferences:
                    is_protected = False
                    if not barrier_events:
                        # 没有定义屏障，则任何潜在干扰都是违规
                        is_protected = False
                    else:
                        for barrier in barrier_events:
                            if i_event.target != barrier.target: continue
                            # 屏障保护条件：interference -> barrier -> end
                            if self.ccpg.happens_before(i_event, barrier) and \
                               self.ccpg.happens_before(barrier, s_end):
                                is_protected = True
                                break # 只要有一个屏障保护即可
                    
                    if not is_protected:
                        violations.append(Violation(s_start, s_end, i_event))
                        
        print(f"  --> Found {len(violations)} violations.")
        return violations

    def _find_corresponding_end_events(self, start_event: 'Event', 
                                     end_events: List['Event']) -> List['Event']:
        """[DEPRECATED] 旧的基于图遍历的配对逻辑"""
        raise NotImplementedError

    def _has_unprotected_async_path(self, start_event: 'Event', end_event: 'Event', 
                                  interference_event: 'Event') -> bool:
        """[DEPRECATED] 旧的核心算法"""
        raise NotImplementedError

    def _check_reachability_across_spawn(self, start_node: 'Node', end_node: 'Node') -> bool:
        """[DEPRECATED] 旧的基于节点BFS的检查"""
        raise NotImplementedError

    def _check_reachability(self, start_node: 'Node', end_node: 'Node', 
                          edge_types_to_follow: List[EdgeType]) -> bool:
        """[DEPRECATED] 旧的基于节点BFS的检查"""
        raise NotImplementedError

    def _get_nodes_between(self, start_node: 'Node', end_node: Optional['Node']) -> List['Node']:
        """[DEPRECATED] 旧的基于节点CFG遍历的逻辑"""
        raise NotImplementedError
