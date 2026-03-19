"""
事件级 ECFG（扩展控制流图）构建器。

我们不直接在“语句级 CPG”上跑协议规则，而是把分析对象提升到 CCPG 的 Event：
- 顺序边：线程内 event order
- 异步边：dispatch/fork -> handler entry（由线程分析器注入的合成 entry event 作为锚点）
- （可扩展）join、barrier 等边
"""

from __future__ import annotations

from collections import defaultdict, deque
from dataclasses import dataclass
from typing import Dict, Set, Iterable, Optional, Tuple, List

from concord.ccpg import CCPG, Event


@dataclass
class EventGraph:
    succ: Dict[Event, Set[Event]]
    pred: Dict[Event, Set[Event]]

    def __init__(self):
        self.succ = defaultdict(set)
        self.pred = defaultdict(set)

    def add_edge(self, a: Event, b: Event):
        if a == b:
            return
        self.succ[a].add(b)
        self.pred[b].add(a)

    def successors(self, e: Event) -> Set[Event]:
        return self.succ.get(e, set())

    def predecessors(self, e: Event) -> Set[Event]:
        return self.pred.get(e, set())

    def reachable_reverse(
        self,
        start: Event,
        blocked: Optional[Set[Event]] = None,
        limit: Optional[int] = None,
    ) -> Set[Event]:
        """
        反向可达：从 start 沿 pred 反向遍历。
        blocked：不可穿越的节点集合（注意：start 若在 blocked 中仍会被包含）
        """
        blocked = blocked or set()
        visited: Set[Event] = set()
        q = deque([start])
        steps = 0
        while q:
            cur = q.popleft()
            if cur in visited:
                continue
            visited.add(cur)
            if limit is not None:
                steps += 1
                if steps > limit:
                    break
            for p in self.pred.get(cur, ()):
                if p in visited:
                    continue
                if p in blocked:
                    continue
                q.append(p)
        return visited


def _find_thread_entry_event(thread) -> Optional[Event]:
    # 优先找我们注入的合成 entry event
    for e in thread.events:
        if getattr(e, "metadata", {}).get("category") == "HANDLER_ENTRY":
            return e
    # 退化：线程的第一个事件
    return thread.events[0] if thread.events else None


def build_event_graph(ccpg: CCPG) -> EventGraph:
    g = EventGraph()

    # 1) 线程内程序顺序边
    for thread in ccpg.threads:
        events = list(thread.events)
        # order 已在 add_event 里设定；这里按 order 排序更稳
        events.sort(key=lambda e: e.order)
        for i in range(len(events) - 1):
            g.add_edge(events[i], events[i + 1])

    # 2) 异步边：fork/dispatch -> 子线程入口
    for thread in ccpg.threads:
        if thread.is_main_thread():
            continue
        if not thread.fork_event:
            continue
        entry_event = _find_thread_entry_event(thread)
        if entry_event:
            g.add_edge(thread.fork_event, entry_event)

    # 3) join 边：子线程最后事件 -> join（如果 join 事件存在）
    for thread in ccpg.threads:
        if thread.is_main_thread():
            continue
        if not thread.join_event:
            continue
        if not thread.events:
            continue
        # last event：排除 join 本身（join 在父线程）
        last_child = sorted(thread.events, key=lambda e: e.order)[-1]
        g.add_edge(last_child, thread.join_event)

    return g

