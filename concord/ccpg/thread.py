"""
抽象线程

Thread表示程序执行中的一个线程，包含该线程的所有事件和执行信息
"""

from typing import Optional, Set, List, Dict
from collections import defaultdict
from concord.cpg import Node
from .event import Event, EventType


class Thread:
    """抽象线程
    
    Thread表示程序中的一个执行线程，可能是：
    - 主线程
    - pthread_create创建的线程
    - std::thread创建的线程
    """
    
    def __init__(self, thread_id: str):
        self.id = thread_id
        
        # 事件集合
        self.events: List[Event] = []
        self.events_by_type: Dict[EventType, List[Event]] = defaultdict(list)
        self.events_by_id: Dict[str, Event] = {}
        
        # 线程创建信息
        self.entry_function: Optional[Node] = None
        self.fork_event: Optional[Event] = None  # 创建此线程的事件
        self.join_event: Optional[Event] = None  # 汇合此线程的事件
        self.exit_event: Optional[Event] = None  # 线程退出事件
        
        # 线程创建树
        self.parent: Optional['Thread'] = None
        self.children: Set['Thread'] = set()
        
        # 线程执行的函数集合
        self.functions: Set[Node] = set()
        
        # 标记
        self._is_main = False
    
    def add_event(self, event: Event):
        """添加事件"""
        event.thread = self
        event.order = len(self.events)
        self.events.append(event)
        self.events_by_type[event.type].append(event)
        self.events_by_id[event.id] = event
    
    def get_events_by_type(self, event_type: EventType) -> List[Event]:
        """获取指定类型的事件"""
        return self.events_by_type.get(event_type, [])
    
    def get_event_by_id(self, event_id: str) -> Optional[Event]:
        """根据ID获取事件"""
        return self.events_by_id.get(event_id)
    
    def add_child(self, child: 'Thread'):
        """添加子线程"""
        self.children.add(child)
        child.parent = self
    
    def is_main_thread(self) -> bool:
        """是否为主线程"""
        return self._is_main
    
    def set_main_thread(self, is_main: bool = True):
        """设置为主线程"""
        self._is_main = is_main
    
    def is_ancestor_of(self, other: 'Thread') -> bool:
        """是否为另一个线程的祖先"""
        current = other.parent
        while current:
            if current == self:
                return True
            current = current.parent
        return False
    
    def is_descendant_of(self, other: 'Thread') -> bool:
        """是否为另一个线程的后代"""
        return other.is_ancestor_of(self)
    
    def is_sibling_of(self, other: 'Thread') -> bool:
        """是否为兄弟线程（同一父线程）"""
        return self.parent is not None and self.parent == other.parent
    
    def get_lock_events(self) -> List[Event]:
        """获取所有锁相关事件"""
        lock_types = {
            EventType.MUTEX_LOCK, EventType.MUTEX_UNLOCK,
            EventType.RWLOCK_RDLOCK, EventType.RWLOCK_WRLOCK, EventType.RWLOCK_UNLOCK,
            EventType.SPIN_LOCK, EventType.SPIN_UNLOCK,
        }
        return [e for e in self.events if e.type in lock_types]
    
    def get_memory_events(self) -> List[Event]:
        """获取所有内存访问事件"""
        memory_types = {
            EventType.MEMORY_READ, EventType.MEMORY_WRITE,
            EventType.MEMORY_ALLOC, EventType.MEMORY_FREE,
        }
        return [e for e in self.events if e.type in memory_types]
    
    def get_sync_events(self) -> List[Event]:
        """获取所有同步事件"""
        return [e for e in self.events if e.is_sync_event()]
    
    def __str__(self):
        parent_str = f" parent={self.parent.id}" if self.parent else ""
        children_str = f" children={len(self.children)}" if self.children else ""
        return f"Thread[{self.id}: {len(self.events)} events{parent_str}{children_str}]"
    
    def __repr__(self):
        return self.__str__()
    
    def __hash__(self):
        return hash(self.id)
    
    def __eq__(self, other):
        if not isinstance(other, Thread):
            return False
        return self.id == other.id


class Lock:
    """锁抽象
    
    Lock表示程序中的一个同步对象（mutex, rwlock, spin lock等）
    """
    
    def __init__(self, lock_id: str, lock_name: str):
        self.id = lock_id
        self.name = lock_name  # 锁变量名
        
        # 锁操作事件
        self.acquire_events: List[Event] = []
        self.release_events: List[Event] = []
        self.trylock_events: List[Event] = []
    
    def add_acquire(self, event: Event):
        """添加获取锁事件"""
        self.acquire_events.append(event)
    
    def add_release(self, event: Event):
        """添加释放锁事件"""
        self.release_events.append(event)
    
    def add_trylock(self, event: Event):
        """添加尝试锁事件"""
        self.trylock_events.append(event)
    
    def get_all_operations(self) -> List[Event]:
        """获取所有锁操作"""
        return self.acquire_events + self.release_events + self.trylock_events
    
    def __str__(self):
        return f"Lock[{self.name}: {len(self.acquire_events)} acquires, {len(self.release_events)} releases]"
    
    def __repr__(self):
        return self.__str__()


class Semaphore:
    """信号量抽象"""
    
    def __init__(self, sem_id: str, sem_name: str, initial_value: int = 1):
        self.id = sem_id
        self.name = sem_name
        self.initial_value = initial_value
        
        # 信号量操作
        self.wait_events: List[Event] = []
        self.post_events: List[Event] = []
    
    def add_wait(self, event: Event):
        self.wait_events.append(event)
    
    def add_post(self, event: Event):
        self.post_events.append(event)
    
    def is_binary(self) -> bool:
        """是否为二元信号量"""
        return self.initial_value == 1
    
    def is_counting(self) -> bool:
        """是否为计数信号量"""
        return self.initial_value > 1
    
    def __str__(self):
        return f"Semaphore[{self.name}: init={self.initial_value}, {len(self.wait_events)} waits, {len(self.post_events)} posts]"


class Barrier:
    """屏障抽象"""
    
    def __init__(self, barrier_id: str, barrier_name: str, participant_count: int):
        self.id = barrier_id
        self.name = barrier_name
        self.participant_count = participant_count
        
        # 屏障等待事件（按phase分组）
        self.wait_events_by_phase: Dict[int, List[Event]] = defaultdict(list)
    
    def add_wait(self, event: Event, phase: int = 0):
        """添加屏障等待事件"""
        self.wait_events_by_phase[phase].append(event)
    
    def get_all_waits(self) -> List[Event]:
        """获取所有等待事件"""
        return [e for events in self.wait_events_by_phase.values() for e in events]
    
    def __str__(self):
        total_waits = len(self.get_all_waits())
        return f"Barrier[{self.name}: {self.participant_count} participants, {total_waits} waits across {len(self.wait_events_by_phase)} phases]"


class ConditionVariable:
    """条件变量抽象"""
    
    def __init__(self, cond_id: str, cond_name: str):
        self.id = cond_id
        self.name = cond_name
        self.associated_mutex: Optional[str] = None
        
        # 条件变量操作
        self.wait_events: List[Event] = []
        self.signal_events: List[Event] = []
        self.broadcast_events: List[Event] = []
    
    def add_wait(self, event: Event):
        self.wait_events.append(event)
    
    def add_signal(self, event: Event):
        self.signal_events.append(event)
    
    def add_broadcast(self, event: Event):
        self.broadcast_events.append(event)
    
    def __str__(self):
        return f"CondVar[{self.name}: {len(self.wait_events)} waits, {len(self.signal_events)} signals, {len(self.broadcast_events)} broadcasts]"

