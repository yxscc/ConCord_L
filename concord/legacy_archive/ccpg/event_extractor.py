"""
事件提取器

从CPG中识别并提取所有并发相关的事件
"""

import re
from typing import List, Optional, Dict
from concord.cpg import CPG, Node
from .event import (
    Event, EventType, Location, Context,
    SemaphoreEvent, BarrierEvent, AtomicEvent, SpinWaitEvent, RWLockEvent
)


class EventExtractor:
    """事件提取器
    
    从CPG中识别以下事件：
    1. API调用事件（pthread_*, std::*, sem_*, 等）
    2. 循环等待事件（busy waiting）
    3. 内存访问事件（用于数据竞争检测）
    """
    
    # API模式映射表
    API_PATTERNS = {
        # ===== Thread APIs =====
        'pthread_create': EventType.THREAD_CREATE,
        'std::thread': EventType.THREAD_CREATE,
        'pthread_join': EventType.THREAD_JOIN,
        'pthread_detach': EventType.THREAD_DETACH,
        'pthread_exit': EventType.THREAD_EXIT,
        
        # ===== Mutex APIs =====
        'pthread_mutex_lock': EventType.MUTEX_LOCK,
        'pthread_mutex_unlock': EventType.MUTEX_UNLOCK,
        'pthread_mutex_trylock': EventType.MUTEX_TRYLOCK,
        'pthread_mutex_init': EventType.MUTEX_INIT,
        'pthread_mutex_destroy': EventType.MUTEX_DESTROY,
        'std::mutex::lock': EventType.MUTEX_LOCK,
        'std::mutex::unlock': EventType.MUTEX_UNLOCK,
        'std::mutex::try_lock': EventType.MUTEX_TRYLOCK,
        'mutex_lock': EventType.MUTEX_LOCK,
        'mutex_unlock': EventType.MUTEX_UNLOCK,
        
        # ===== Semaphore APIs =====
        'sem_wait': EventType.SEM_WAIT,
        'sem_post': EventType.SEM_POST,
        'sem_trywait': EventType.SEM_TRYWAIT,
        'sem_init': EventType.SEM_INIT,
        'sem_destroy': EventType.SEM_DESTROY,
        
        # ===== Condition Variable APIs =====
        'pthread_cond_wait': EventType.COND_WAIT,
        'pthread_cond_signal': EventType.COND_SIGNAL,
        'pthread_cond_broadcast': EventType.COND_BROADCAST,
        'pthread_cond_timedwait': EventType.COND_TIMEDWAIT,
        'pthread_cond_init': EventType.COND_INIT,
        'pthread_cond_destroy': EventType.COND_DESTROY,
        'std::condition_variable::wait': EventType.COND_WAIT,
        'std::condition_variable::notify_one': EventType.COND_SIGNAL,
        'std::condition_variable::notify_all': EventType.COND_BROADCAST,
        
        # ===== Barrier APIs =====
        'pthread_barrier_init': EventType.BARRIER_INIT,
        'pthread_barrier_wait': EventType.BARRIER_WAIT,
        'pthread_barrier_destroy': EventType.BARRIER_DESTROY,
        
        # ===== Read-Write Lock APIs =====
        'pthread_rwlock_rdlock': EventType.RWLOCK_RDLOCK,
        'pthread_rwlock_wrlock': EventType.RWLOCK_WRLOCK,
        'pthread_rwlock_unlock': EventType.RWLOCK_UNLOCK,
        'pthread_rwlock_tryrdlock': EventType.RWLOCK_TRYRDLOCK,
        'pthread_rwlock_trywrlock': EventType.RWLOCK_TRYWRLOCK,
        
        # ===== Atomic Operations =====
        'atomic_load': EventType.ATOMIC_LOAD,
        'atomic_store': EventType.ATOMIC_STORE,
        'atomic_fetch_add': EventType.ATOMIC_RMW,
        'atomic_fetch_sub': EventType.ATOMIC_RMW,
        'atomic_fetch_and': EventType.ATOMIC_RMW,
        'atomic_fetch_or': EventType.ATOMIC_RMW,
        'atomic_compare_exchange': EventType.ATOMIC_CAS,
        'atomic_exchange': EventType.ATOMIC_RMW,
        '__sync_fetch_and_add': EventType.ATOMIC_RMW,
        '__sync_fetch_and_sub': EventType.ATOMIC_RMW,
        '__sync_lock_test_and_set': EventType.ATOMIC_RMW,
        '__atomic_load': EventType.ATOMIC_LOAD,
        '__atomic_store': EventType.ATOMIC_STORE,
        
        # ===== Spin Lock APIs =====
        'spin_lock': EventType.SPIN_LOCK,
        'spin_unlock': EventType.SPIN_UNLOCK,
        
        # ===== Once APIs =====
        'pthread_once': EventType.ONCE_INIT,
        'call_once': EventType.ONCE_INIT,
        
        # ===== Memory APIs =====
        'malloc': EventType.MEMORY_ALLOC,
        'calloc': EventType.MEMORY_ALLOC,
        'realloc': EventType.MEMORY_ALLOC,
        'free': EventType.MEMORY_FREE,
        'new': EventType.MEMORY_ALLOC,
        'delete': EventType.MEMORY_FREE,
    }
    
    def __init__(self, cpg: CPG):
        self.cpg = cpg
        self.event_id_counter = 0
        self.extracted_events: List[Event] = []
    
    def extract_all_events(self) -> List[Event]:
        """提取所有事件"""
        print("开始提取事件...")
        
        # 1. 提取API调用事件
        api_events = self._extract_api_events()
        print(f"  提取了 {len(api_events)} 个API调用事件")
        
        # 2. 提取循环等待事件
        spin_events = self._extract_spin_wait_events()
        print(f"  提取了 {len(spin_events)} 个循环等待事件")
        
        # 3. 提取内存访问事件（用于数据竞争检测）
        memory_events = self._extract_memory_access_events()
        print(f"  提取了 {len(memory_events)} 个内存访问事件")
        
        all_events = api_events + spin_events + memory_events
        self.extracted_events = all_events
        
        print(f"总共提取了 {len(all_events)} 个事件")
        return all_events
    
    def _extract_api_events(self) -> List[Event]:
        """提取API调用事件"""
        events = []
        
        for node in self.cpg.get_all_nodes():
            signature = node.get_signature()
            if not signature:
                continue
            
            # 匹配API模式
            event_type = self._match_api_pattern(signature)
            if event_type:
                event = self._create_event(node, event_type)
                if event:
                    events.append(event)
        
        return events
    
    def _match_api_pattern(self, signature: str) -> Optional[EventType]:
        """匹配API模式"""
        signature_lower = signature.lower()
        
        # 按照优先级匹配（更具体的先匹配）
        for api_pattern, event_type in self.API_PATTERNS.items():
            if api_pattern.lower() in signature_lower:
                return event_type
        
        return None
    
    def _create_event(self, node: Node, event_type: EventType) -> Optional[Event]:
        """创建事件对象"""
        event_id = f"event_{self.event_id_counter}"
        self.event_id_counter += 1
        
        # 提取位置信息
        location = self._extract_location(node)
        
        # 提取操作目标
        target = self._extract_target(node, event_type)
        
        # 判断是否为读/写
        is_read, is_write = self._classify_access(event_type)
        
        # 创建基础Event或特化Event
        if event_type in [EventType.SEM_WAIT, EventType.SEM_POST, EventType.SEM_INIT]:
            initial_value = self._extract_semaphore_init_value(node)
            event = SemaphoreEvent(
                id=event_id,
                type=event_type,
                node=node,
                location=location,
                target=target,
                is_read=is_read,
                is_write=is_write,
                initial_value=initial_value
            )
        
        elif event_type == EventType.BARRIER_WAIT:
            participant_count = self._extract_barrier_count(node)
            event = BarrierEvent(
                id=event_id,
                type=event_type,
                node=node,
                location=location,
                target=target,
                participant_count=participant_count
            )
        
        elif event_type in [EventType.ATOMIC_LOAD, EventType.ATOMIC_STORE, EventType.ATOMIC_RMW]:
            memory_order = self._extract_memory_order(node)
            event = AtomicEvent(
                id=event_id,
                type=event_type,
                node=node,
                location=location,
                target=target,
                is_read=(event_type in [EventType.ATOMIC_LOAD, EventType.ATOMIC_RMW]),
                is_write=(event_type in [EventType.ATOMIC_STORE, EventType.ATOMIC_RMW]),
                memory_order=memory_order
            )
        
        elif event_type in [EventType.RWLOCK_RDLOCK, EventType.RWLOCK_WRLOCK]:
            lock_mode = "read" if event_type == EventType.RWLOCK_RDLOCK else "write"
            event = RWLockEvent(
                id=event_id,
                type=event_type,
                node=node,
                location=location,
                target=target,
                lock_mode=lock_mode
            )
        
        else:
            # 普通Event
            event = Event(
                id=event_id,
                type=event_type,
                node=node,
                location=location,
                target=target,
                is_read=is_read,
                is_write=is_write
            )
        
        return event
    
    def _extract_location(self, node: Node) -> Location:
        """提取代码位置"""
        props = node.properties
        
        file = props.get('belongFile', '') or props.get('file', '') or 'unknown'
        line = props.get('lineno', 0) or props.get('line', 0) or 0
        function = self._extract_function_name(node)
        
        return Location(file=file, line=line, function=function)
    
    def _extract_function_name(self, node: Node) -> str:
        """提取函数名"""
        # 简化版本：从签名中提取
        # TODO: 更精确的函数名提取
        return "unknown_function"
    
    def _extract_target(self, node: Node, event_type: EventType) -> Optional[str]:
        """提取操作目标（变量名、锁名等）"""
        signature = node.get_signature()
        
        # 对于锁、信号量等，提取第一个参数
        if event_type in [
            EventType.MUTEX_LOCK, EventType.MUTEX_UNLOCK,
            EventType.SEM_WAIT, EventType.SEM_POST,
            EventType.RWLOCK_RDLOCK, EventType.RWLOCK_WRLOCK, EventType.RWLOCK_UNLOCK
        ]:
            target = self._extract_first_argument(signature)
            return target
        
        # 对于内存操作，提取指针/变量名
        if event_type in [EventType.MEMORY_ALLOC, EventType.MEMORY_FREE]:
            # free(ptr) -> ptr
            match = re.search(r'\(([^)]+)\)', signature)
            if match:
                return match.group(1).strip().split(',')[0]
        
        return None
    
    def _extract_first_argument(self, signature: str) -> Optional[str]:
        """提取函数调用的第一个参数"""
        # 简单的正则匹配：func(arg1, arg2, ...) -> arg1
        match = re.search(r'\(([^,)]+)', signature)
        if match:
            arg = match.group(1).strip()
            # 去除&符号
            arg = arg.lstrip('&')
            return arg
        return None
    
    def _classify_access(self, event_type: EventType) -> tuple:
        """分类访问类型（读/写）"""
        read_types = {EventType.MEMORY_READ, EventType.ATOMIC_LOAD}
        write_types = {EventType.MEMORY_WRITE, EventType.ATOMIC_STORE, EventType.MEMORY_FREE}
        rmw_types = {EventType.ATOMIC_RMW, EventType.ATOMIC_CAS}
        
        is_read = event_type in read_types or event_type in rmw_types
        is_write = event_type in write_types or event_type in rmw_types
        
        return is_read, is_write
    
    def _extract_semaphore_init_value(self, node: Node) -> int:
        """提取信号量初始值"""
        # sem_init(&sem, 0, initial_value)
        signature = node.get_signature()
        match = re.search(r'sem_init\([^,]+,[^,]+,\s*(\d+)', signature)
        if match:
            return int(match.group(1))
        return 1  # 默认值
    
    def _extract_barrier_count(self, node: Node) -> int:
        """提取屏障参与线程数"""
        # pthread_barrier_init(&barrier, NULL, count)
        signature = node.get_signature()
        match = re.search(r'barrier_init\([^,]+,[^,]+,\s*(\d+)', signature)
        if match:
            return int(match.group(1))
        return 0
    
    def _extract_memory_order(self, node: Node) -> str:
        """提取原子操作的内存序"""
        signature = node.get_signature()
        
        if 'memory_order_relaxed' in signature:
            return 'relaxed'
        elif 'memory_order_acquire' in signature:
            return 'acquire'
        elif 'memory_order_release' in signature:
            return 'release'
        elif 'memory_order_acq_rel' in signature:
            return 'acq_rel'
        elif 'memory_order_seq_cst' in signature:
            return 'seq_cst'
        
        # 默认为seq_cst
        return 'seq_cst'
    
    def _extract_spin_wait_events(self) -> List[Event]:
        """提取循环等待事件
        
        识别busy waiting模式：
        1. 循环节点
        2. 循环体小
        3. 包含共享变量读取
        4. 没有阻塞调用
        """
        spin_events = []
        
        # 获取所有可能的循环节点
        # TODO: 需要CPG提供循环识别
        # 这里先返回空列表
        
        return spin_events
    
    def _extract_memory_access_events(self) -> List[Event]:
        """提取内存访问事件
        
        用于数据竞争检测
        """
        memory_events = []
        
        # 识别赋值语句作为写操作
        for node in self.cpg.get_all_nodes():
            signature = node.get_signature()
            if not signature:
                continue
            
            # 简单的启发式：包含'='但不是比较运算符
            if '=' in signature and not any(op in signature for op in ['==', '!=', '<=', '>=']):
                # 这是一个赋值语句
                event_id = f"event_{self.event_id_counter}"
                self.event_id_counter += 1
                
                location = self._extract_location(node)
                target = self._extract_assignment_target(signature)
                
                event = Event(
                    id=event_id,
                    type=EventType.MEMORY_WRITE,
                    node=node,
                    location=location,
                    target=target,
                    is_write=True
                )
                
                memory_events.append(event)
        
        return memory_events
    
    def _extract_assignment_target(self, signature: str) -> Optional[str]:
        """从赋值语句中提取变量名"""
        # 简单匹配：var = ...
        match = re.match(r'^\s*([a-zA-Z_][a-zA-Z0-9_]*)\s*=', signature)
        if match:
            return match.group(1)
        
        # 指针赋值：*ptr = ...
        match = re.match(r'^\s*\*\s*([a-zA-Z_][a-zA-Z0-9_]*)\s*=', signature)
        if match:
            return match.group(1)
        
        return None

