"""
并发事件抽象

Event是CCPG的核心抽象，表示程序中的并发相关操作
"""

from dataclasses import dataclass, field
from enum import Enum
from typing import Optional, Set, List, Dict, Any
from concord.cpg import Node


class EventType(Enum):
    """并发事件类型"""
    
    # ===== 线程管理 =====
    THREAD_CREATE = "thread_create"
    THREAD_EXIT = "thread_exit"
    THREAD_JOIN = "thread_join"
    THREAD_DETACH = "thread_detach"
    
    # ===== 互斥锁 =====
    MUTEX_LOCK = "mutex_lock"
    MUTEX_UNLOCK = "mutex_unlock"
    MUTEX_TRYLOCK = "mutex_trylock"
    MUTEX_INIT = "mutex_init"
    MUTEX_DESTROY = "mutex_destroy"
    
    # ===== 信号量 =====
    SEM_WAIT = "sem_wait"
    SEM_POST = "sem_post"
    SEM_TRYWAIT = "sem_trywait"
    SEM_INIT = "sem_init"
    SEM_DESTROY = "sem_destroy"
    
    # ===== 条件变量 =====
    COND_WAIT = "cond_wait"
    COND_SIGNAL = "cond_signal"
    COND_BROADCAST = "cond_broadcast"
    COND_TIMEDWAIT = "cond_timedwait"
    COND_INIT = "cond_init"
    COND_DESTROY = "cond_destroy"
    
    # ===== 屏障 =====
    BARRIER_INIT = "barrier_init"
    BARRIER_WAIT = "barrier_wait"
    BARRIER_DESTROY = "barrier_destroy"
    
    # ===== 读写锁 =====
    RWLOCK_RDLOCK = "rwlock_rdlock"
    RWLOCK_WRLOCK = "rwlock_wrlock"
    RWLOCK_UNLOCK = "rwlock_unlock"
    RWLOCK_TRYRDLOCK = "rwlock_tryrdlock"
    RWLOCK_TRYWRLOCK = "rwlock_trywrlock"
    
    # ===== 原子操作 =====
    ATOMIC_LOAD = "atomic_load"
    ATOMIC_STORE = "atomic_store"
    ATOMIC_RMW = "atomic_rmw"
    ATOMIC_CAS = "atomic_cas"
    ATOMIC_FENCE = "atomic_fence"
    
    # ===== 自旋锁/循环等待 =====
    SPIN_LOCK = "spin_lock"
    SPIN_UNLOCK = "spin_unlock"
    SPIN_WAIT = "spin_wait"
    
    # ===== 内存操作 =====
    MEMORY_READ = "memory_read"
    MEMORY_WRITE = "memory_write"
    MEMORY_ALLOC = "memory_alloc"
    MEMORY_FREE = "memory_free"
    
    # ===== 其他 =====
    ONCE_INIT = "once_init"
    FUNCTION_CALL = "function_call"
    FUNCTION_RETURN = "function_return"


@dataclass
class Location:
    """代码位置"""
    file: str
    line: int
    function: str
    column: Optional[int] = None
    
    def __hash__(self):
        return hash((self.file, self.line, self.function))
    
    def __str__(self):
        col_str = f":{self.column}" if self.column else ""
        return f"{self.file}:{self.line}{col_str} (in {self.function})"
    
    def __repr__(self):
        return f"Location({self.file}:{self.line} in {self.function})"


class Context:
    """调用上下文 (Call Stack)"""
    
    def __init__(self):
        self.call_stack: List[Node] = []
    
    def push(self, node: Node):
        """进入函数调用"""
        self.call_stack.append(node)
    
    def pop(self):
        """退出函数调用"""
        if self.call_stack:
            self.call_stack.pop()
    
    def clone(self) -> 'Context':
        """克隆上下文"""
        new_ctx = Context()
        new_ctx.call_stack = self.call_stack.copy()
        return new_ctx
    
    def depth(self) -> int:
        """调用深度"""
        return len(self.call_stack)
    
    def contains(self, node: Node) -> bool:
        """是否包含某个节点"""
        return node in self.call_stack
    
    def __hash__(self):
        return hash(tuple(id(n) for n in self.call_stack))
    
    def __eq__(self, other):
        if not isinstance(other, Context):
            return False
        return self.call_stack == other.call_stack
    
    def __str__(self):
        if not self.call_stack:
            return "Context[]"
        stack_str = " -> ".join(n.get_signature()[:30] for n in self.call_stack)
        return f"Context[{stack_str}]"


@dataclass
class Event:
    """并发事件
    
    Event是CCPG的核心抽象，表示程序中可能发生的并发相关操作。
    每个Event都有明确的类型、位置、所属线程等信息。
    """
    
    # 基本信息
    id: str
    type: EventType
    node: Node  # 对应的CPG节点
    location: Location
    
    # 线程信息
    thread: Optional['Thread'] = None
    context: Context = field(default_factory=Context)
    order: int = 0  # 线程内的执行顺序
    
    # 同步信息
    lockset: Set[str] = field(default_factory=set)  # 持有的锁集合
    
    # 操作目标
    target: Optional[str] = None  # 操作的对象（变量名、锁名等）
    is_read: bool = False
    is_write: bool = False
    
    # Happens-Before关系
    hb_successors: Set['Event'] = field(default_factory=set)
    hb_predecessors: Set['Event'] = field(default_factory=set)
    
    # 额外属性（用于扩展）
    metadata: Dict[str, Any] = field(default_factory=dict)
    
    def add_hb_successor(self, event: 'Event'):
        """添加happens-before后继"""
        self.hb_successors.add(event)
        event.hb_predecessors.add(self)
    
    def add_hb_predecessor(self, event: 'Event'):
        """添加happens-before前驱"""
        self.hb_predecessors.add(event)
        event.hb_successors.add(self)
    
    def is_sync_event(self) -> bool:
        """是否为同步事件"""
        sync_types = {
            EventType.MUTEX_LOCK, EventType.MUTEX_UNLOCK,
            EventType.SEM_WAIT, EventType.SEM_POST,
            EventType.COND_WAIT, EventType.COND_SIGNAL, EventType.COND_BROADCAST,
            EventType.BARRIER_WAIT,
            EventType.RWLOCK_RDLOCK, EventType.RWLOCK_WRLOCK, EventType.RWLOCK_UNLOCK,
            EventType.SPIN_LOCK, EventType.SPIN_UNLOCK,
            EventType.ATOMIC_FENCE,
        }
        return self.type in sync_types
    
    def is_memory_event(self) -> bool:
        """是否为内存访问事件"""
        return self.type in {
            EventType.MEMORY_READ,
            EventType.MEMORY_WRITE,
            EventType.MEMORY_ALLOC,
            EventType.MEMORY_FREE,
        }
    
    def is_lock_event(self) -> bool:
        """是否为锁相关事件"""
        return self.type in {
            EventType.MUTEX_LOCK, EventType.MUTEX_UNLOCK, EventType.MUTEX_TRYLOCK,
            EventType.RWLOCK_RDLOCK, EventType.RWLOCK_WRLOCK, EventType.RWLOCK_UNLOCK,
            EventType.SPIN_LOCK, EventType.SPIN_UNLOCK,
        }
    
    def get_sync_object(self) -> Optional[str]:
        """获取同步对象的名称（锁名、信号量名等）"""
        return self.target
    
    def __str__(self):
        thread_str = f"T{self.thread.id}" if self.thread else "T?"
        target_str = f" on {self.target}" if self.target else ""
        lockset_str = f" locks:{self.lockset}" if self.lockset else ""
        return f"Event[{self.id}: {self.type.value}{target_str} @ {self.location} in {thread_str}{lockset_str}]"
    
    def __repr__(self):
        return self.__str__()
    
    def __hash__(self):
        return hash(self.id)
    
    def __eq__(self, other):
        if not isinstance(other, Event):
            return False
        return self.id == other.id


# 特化的事件类型（可选，提供更丰富的接口）

@dataclass
class SemaphoreEvent(Event):
    """信号量事件"""
    initial_value: int = 1  # 信号量初始值
    
    def is_binary_semaphore(self) -> bool:
        """是否为二元信号量"""
        return self.initial_value == 1
    
    def is_counting_semaphore(self) -> bool:
        """是否为计数信号量"""
        return self.initial_value > 1


@dataclass
class BarrierEvent(Event):
    """屏障事件"""
    participant_count: int = 0  # 参与线程数
    phase: int = 0  # 第几轮（屏障可以重用）


@dataclass
class AtomicEvent(Event):
    """原子操作事件"""
    memory_order: str = "seq_cst"  # relaxed, acquire, release, acq_rel, seq_cst
    
    def is_release(self) -> bool:
        """是否具有release语义"""
        return self.memory_order in {"release", "acq_rel", "seq_cst"}
    
    def is_acquire(self) -> bool:
        """是否具有acquire语义"""
        return self.memory_order in {"acquire", "acq_rel", "seq_cst"}


@dataclass
class SpinWaitEvent(Event):
    """循环等待事件"""
    loop_node: Optional[Node] = None
    wait_condition: Optional[str] = None  # 等待条件


@dataclass
class RWLockEvent(Event):
    """读写锁事件"""
    lock_mode: str = "read"  # "read" or "write"
    
    def is_read_lock(self) -> bool:
        return self.lock_mode == "read"
    
    def is_write_lock(self) -> bool:
        return self.lock_mode == "write"

