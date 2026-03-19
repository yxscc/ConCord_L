"""
事件查询构建器

提供链式查询接口，用于过滤和查询事件
"""

from typing import List, Optional, Callable, Dict, Any, TYPE_CHECKING
from collections import defaultdict
from dataclasses import dataclass, field
import re

if TYPE_CHECKING:
    from concord.ccpg import CCPG, Event, EventType


@dataclass
class EventPattern:
    """
    用于描述一类事件的模式，作为查询的输入。
    """
    type: Optional['EventType'] = None
    target: Optional[str] = None
    in_function: Optional[str] = None

    def __repr__(self) -> str:
        parts = []
        if self.type:
            parts.append(f"type={self.type.name}")
        if self.target:
            parts.append(f"target='{self.target}'")
        if self.in_function:
            parts.append(f"in_function='{self.in_function}'")
        return f"EventPattern({', '.join(parts)})"


class EventQuery:
    """事件查询构建器（支持链式调用）
    
    提供流式的API来过滤和查询事件。每个方法返回一个新的EventQuery对象，
    支持链式调用。
    
    Example:
        >>> q = EventQuery(ccpg)
        >>> writes = (q.of_type(EventType.MEMORY_WRITE)
        ...            .in_thread("worker")
        ...            .unprotected()
        ...            .all())
    """
    
    def __init__(self, ccpg: 'CCPG', events: Optional[List['Event']] = None):
        """初始化事件查询
        
        Args:
            ccpg: CCPG对象
            events: 初始事件列表，如果为None则使用所有事件
        """
        self.ccpg = ccpg
        self._events = events if events is not None else ccpg.get_all_events()
    
    # ========== 类型过滤 ==========
    
    def of_type(self, event_type: 'EventType') -> 'EventQuery':
        """过滤事件类型
        
        Args:
            event_type: 事件类型
            
        Returns:
            新的EventQuery对象
            
        Example:
            >>> q.events().of_type(EventType.MUTEX_LOCK).all()
        """
        filtered = [e for e in self._events if e.type == event_type]
        return EventQuery(self.ccpg, filtered)
    
    def of_types(self, *event_types: 'EventType') -> 'EventQuery':
        """过滤多个事件类型
        
        Args:
            *event_types: 多个事件类型
            
        Returns:
            新的EventQuery对象
        """
        type_set = set(event_types)
        filtered = [e for e in self._events if e.type in type_set]
        return EventQuery(self.ccpg, filtered)
    
    # ========== 位置过滤 ==========
    
    def at_location(self, file: str, line: Optional[int] = None) -> 'EventQuery':
        """过滤位置
        
        Args:
            file: 文件名（可以是部分匹配）
            line: 行号（可选）
            
        Returns:
            新的EventQuery对象
            
        Example:
            >>> q.events().at_location("Signal.c", 62).all()
        """
        if line is None:
            filtered = [e for e in self._events if file in e.location.file]
        else:
            filtered = [e for e in self._events 
                       if file in e.location.file and e.location.line == line]
        return EventQuery(self.ccpg, filtered)
    
    def in_function(self, func_name: str) -> 'EventQuery':
        """过滤函数
        
        Args:
            func_name: 函数名（可以是部分匹配）
            
        Returns:
            新的EventQuery对象
        """
        def check_func(event: 'Event') -> bool:
            # 优先检查更可靠的线程入口函数信息
            if event.thread and event.thread.entry_function:
                # entry_function 是一个 Node, 我们检查它的 signature
                # Node 的 signature 通常是类似 "worker_thread(void *)" 的形式
                if func_name in event.thread.entry_function.signature:
                    return True
            # 其次，检查从事件位置信息中提取的函数名（可能不准确）
            if func_name in event.location.function:
                return True
            return False

        filtered = [e for e in self._events if check_func(e)]
        return EventQuery(self.ccpg, filtered)
    
    # ========== 线程过滤 ==========
    
    def in_thread(self, thread_id: str) -> 'EventQuery':
        """过滤线程
        
        Args:
            thread_id: 线程ID
            
        Returns:
            新的EventQuery对象
        """
        filtered = [e for e in self._events 
                   if e.thread and e.thread.id == thread_id]
        return EventQuery(self.ccpg, filtered)
    
    def same_thread_as(self, event: 'Event') -> 'EventQuery':
        """同一线程
        
        Args:
            event: 参考事件
            
        Returns:
            新的EventQuery对象
        """
        if not event.thread:
            return EventQuery(self.ccpg, [])
        return self.in_thread(event.thread.id)
    
    # ========== 目标过滤 ==========
    
    def with_target(self, target: str) -> 'EventQuery':
        """过滤操作目标
        
        Args:
            target: 目标名称（变量名、锁名等）
            
        Returns:
            新的EventQuery对象
        """
        filtered = [e for e in self._events if e.target == target]
        return EventQuery(self.ccpg, filtered)
    
    def on_variable(self, var_name: str) -> 'EventQuery':
        """过滤变量访问（with_target的别名）
        
        Args:
            var_name: 变量名
            
        Returns:
            新的EventQuery对象
        """
        return self.with_target(var_name)
    
    # ========== 读写过滤 ==========
    
    def reads(self) -> 'EventQuery':
        """只保留读操作
        
        Returns:
            新的EventQuery对象
        """
        filtered = [e for e in self._events if e.is_read]
        return EventQuery(self.ccpg, filtered)
    
    def writes(self) -> 'EventQuery':
        """只保留写操作
        
        Returns:
            新的EventQuery对象
        """
        filtered = [e for e in self._events if e.is_write]
        return EventQuery(self.ccpg, filtered)
    
    def memory_accesses(self) -> 'EventQuery':
        """只保留内存访问（读或写）
        
        Returns:
            新的EventQuery对象
        """
        filtered = [e for e in self._events if e.is_memory_event()]
        return EventQuery(self.ccpg, filtered)
    
    # ========== 锁集过滤 ==========
    
    def holding_lock(self, lock_name: str) -> 'EventQuery':
        """持有特定锁
        
        Args:
            lock_name: 锁名称
            
        Returns:
            新的EventQuery对象
        """
        filtered = [e for e in self._events if lock_name in e.lockset]
        return EventQuery(self.ccpg, filtered)
    
    def holding_any_lock(self) -> 'EventQuery':
        """持有任意锁
        
        Returns:
            新的EventQuery对象
        """
        filtered = [e for e in self._events if e.lockset]
        return EventQuery(self.ccpg, filtered)
    
    def unprotected(self) -> 'EventQuery':
        """无锁保护
        
        Returns:
            新的EventQuery对象
            
        Example:
            >>> # 查找所有无锁的写操作
            >>> q.events().writes().unprotected().all()
        """
        filtered = [e for e in self._events if not e.lockset]
        return EventQuery(self.ccpg, filtered)
    
    # ========== 关系过滤 ==========
    
    def happens_before(self, event: 'Event') -> 'EventQuery':
        """happens-before某个事件
        
        Args:
            event: 参考事件
            
        Returns:
            新的EventQuery对象
        """
        filtered = [e for e in self._events 
                   if self.ccpg.happens_before(e, event)]
        return EventQuery(self.ccpg, filtered)
    
    def happens_after(self, event: 'Event') -> 'EventQuery':
        """happens-after某个事件
        
        Args:
            event: 参考事件
            
        Returns:
            新的EventQuery对象
        """
        filtered = [e for e in self._events 
                   if self.ccpg.happens_before(event, e)]
        return EventQuery(self.ccpg, filtered)
    
    def concurrent_with(self, event: 'Event') -> 'EventQuery':
        """与某个事件并发
        
        Args:
            event: 参考事件
            
        Returns:
            新的EventQuery对象
            
        Example:
            >>> # 查找与event1并发的所有写操作
            >>> q.events().writes().concurrent_with(event1).all()
        """
        filtered = [e for e in self._events 
                   if self.ccpg.may_happen_concurrently(e, event)]
        return EventQuery(self.ccpg, filtered)
    
    # ========== 自定义过滤 ==========
    
    def filter(self, predicate: Callable[['Event'], bool]) -> 'EventQuery':
        """自定义过滤器
        
        Args:
            predicate: 谓词函数，接收Event返回bool
            
        Returns:
            新的EventQuery对象
            
        Example:
            >>> # 查找order大于100的事件
            >>> q.events().filter(lambda e: e.order > 100).all()
        """
        filtered = [e for e in self._events if predicate(e)]
        return EventQuery(self.ccpg, filtered)
    
    # ========== 终结操作 ==========
    
    def all(self) -> List['Event']:
        """返回所有结果
        
        Returns:
            事件列表
        """
        return self._events
    
    def first(self) -> Optional['Event']:
        """返回第一个结果
        
        Returns:
            Event对象，如果没有结果则返回None
        """
        return self._events[0] if self._events else None
    
    def count(self) -> int:
        """返回结果数量
        
        Returns:
            事件数量
        """
        return len(self._events)
    
    def exists(self) -> bool:
        """判断是否存在结果
        
        Returns:
            如果有至少一个事件则返回True
        """
        return len(self._events) > 0
    
    # ========== 聚合操作 ==========
    
    def group_by(self, key: str) -> Dict[Any, List['Event']]:
        """分组
        
        Args:
            key: 分组键，可以是 'type', 'thread', 'target', 'location'
            
        Returns:
            分组后的字典
            
        Example:
            >>> # 按变量名分组
            >>> groups = q.events().writes().group_by('target')
            >>> for var, events in groups.items():
            ...     print(f"{var}: {len(events)} writes")
        """
        groups = defaultdict(list)
        for event in self._events:
            if key == "type":
                groups[event.type].append(event)
            elif key == "thread":
                groups[event.thread.id if event.thread else None].append(event)
            elif key == "target":
                groups[event.target].append(event)
            elif key == "location":
                groups[str(event.location)].append(event)
            elif key == "file":
                groups[event.location.file].append(event)
            elif key == "function":
                groups[event.location.function].append(event)
            else:
                raise ValueError(f"不支持的分组键: {key}")
        return dict(groups)
    
    def map(self, func: Callable[['Event'], Any]) -> List[Any]:
        """映射
        
        Args:
            func: 映射函数
            
        Returns:
            映射后的列表
            
        Example:
            >>> # 获取所有事件的位置
            >>> locations = q.events().map(lambda e: e.location)
        """
        return [func(e) for e in self._events]
    
    # ========== 调试和展示 ==========
    
    def print_summary(self, limit: int = 10):
        """打印查询结果摘要
        
        Args:
            limit: 最多显示的事件数量
        """
        print(f"查询结果: {len(self._events)} 个事件")
        
        if not self._events:
            print("  (空结果)")
            return
        
        print(f"\n前 {min(limit, len(self._events))} 个事件:")
        for i, event in enumerate(self._events[:limit], 1):
            thread_str = f"T{event.thread.id}" if event.thread else "T?"
            lockset_str = f"[locks:{len(event.lockset)}]" if event.lockset else ""
            print(f"  {i}. {event.type.value:20s} @ {event.location} {thread_str} {lockset_str}")
        
        if len(self._events) > limit:
            print(f"  ... 还有 {len(self._events) - limit} 个事件")
    
    def __repr__(self):
        return f"EventQuery({len(self._events)} events)"

