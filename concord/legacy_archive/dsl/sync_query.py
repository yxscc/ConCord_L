"""
同步原语的DSL包装器

为Lock, Semaphore, Barrier, ConditionVariable提供语义化的查询接口
"""

from typing import List, Tuple, Dict, Any, TYPE_CHECKING
from .event_query import EventQuery

if TYPE_CHECKING:
    from concord.ccpg import CCPG, Event, EventType
    from concord.ccpg.thread import Lock, Semaphore, Barrier, ConditionVariable


class LockWrapper:
    """锁的DSL包装器
    
    提供锁的语义化查询接口，包括临界区、锁持有者、统计信息等。
    
    Example:
        >>> lock = q.lock("data_mutex")
        >>> sections = lock.critical_sections()
        >>> stats = lock.stats()
        >>> holders = lock.holders()
    """
    
    def __init__(self, lock: 'Lock', ccpg: 'CCPG'):
        self.lock = lock
        self.ccpg = ccpg
    
    def acquires(self) -> EventQuery:
        """所有获取锁的事件
        
        Returns:
            EventQuery对象，包含所有acquire事件
        """
        return EventQuery(self.ccpg, self.lock.acquire_events)
    
    def releases(self) -> EventQuery:
        """所有释放锁的事件
        
        Returns:
            EventQuery对象，包含所有release事件
        """
        return EventQuery(self.ccpg, self.lock.release_events)
    
    def trylocks(self) -> EventQuery:
        """所有trylock事件
        
        Returns:
            EventQuery对象，包含所有trylock事件
        """
        return EventQuery(self.ccpg, self.lock.trylock_events)
    
    def critical_sections(self) -> List[Tuple['Event', 'Event']]:
        """返回所有临界区（acquire, release对）
        
        返回每个线程中配对的acquire和release事件。
        
        Returns:
            List of (acquire_event, release_event) tuples
            
        Example:
            >>> for acquire, release in lock.critical_sections():
            ...     print(f"Critical section: {acquire.location} -> {release.location}")
        """
        from concord.ccpg.event import EventType
        
        sections = []
        
        for acquire in self.lock.acquire_events:
            if not acquire.thread:
                continue
            
            # 在同一线程中查找下一个release
            found_release = False
            for event in acquire.thread.events[acquire.order + 1:]:
                # 检查是否是unlock事件
                if event.type in [EventType.MUTEX_UNLOCK, 
                                  EventType.RWLOCK_UNLOCK,
                                  EventType.SPIN_UNLOCK]:
                    if event.target == self.lock.name:
                        sections.append((acquire, event))
                        found_release = True
                        break
        
        return sections
    
    def holders(self) -> EventQuery:
        """所有持有该锁的事件
        
        Returns:
            EventQuery对象，包含lockset中包含此锁的所有事件
        """
        return EventQuery(self.ccpg).holding_lock(self.lock.name)
    
    def stats(self) -> Dict[str, Any]:
        """锁的统计信息
        
        Returns:
            包含统计信息的字典
            
        Example:
            >>> stats = lock.stats()
            >>> print(f"Acquires: {stats['acquires']}")
            >>> print(f"Releases: {stats['releases']}")
            >>> print(f"Threads: {stats['threads']}")
        """
        threads = set()
        for e in self.lock.acquire_events:
            if e.thread:
                threads.add(e.thread.id)
        
        return {
            "name": self.lock.name,
            "acquires": len(self.lock.acquire_events),
            "releases": len(self.lock.release_events),
            "trylocks": len(self.lock.trylock_events),
            "critical_sections": len(self.critical_sections()),
            "threads": len(threads),
            "balanced": len(self.lock.acquire_events) == len(self.lock.release_events),
        }
    
    def is_balanced(self) -> bool:
        """检查锁的获取和释放是否平衡
        
        Returns:
            如果acquire和release数量相等则返回True
        """
        return len(self.lock.acquire_events) == len(self.lock.release_events)


class SemaphoreWrapper:
    """信号量的DSL包装器
    
    提供信号量的语义化查询接口，包括wait-post对、生产者-消费者模式识别等。
    
    Example:
        >>> sem = q.semaphore("resource_sem")
        >>> pairs = sem.wait_post_pairs()
        >>> pattern = sem.producer_consumer_pattern()
    """
    
    def __init__(self, semaphore: 'Semaphore', ccpg: 'CCPG'):
        self.sem = semaphore
        self.ccpg = ccpg
    
    def waits(self) -> EventQuery:
        """所有wait操作
        
        Returns:
            EventQuery对象，包含所有wait事件
        """
        return EventQuery(self.ccpg, self.sem.wait_events)
    
    def posts(self) -> EventQuery:
        """所有post操作
        
        Returns:
            EventQuery对象，包含所有post事件
        """
        return EventQuery(self.ccpg, self.sem.post_events)
    
    def wait_post_pairs(self) -> List[Tuple['Event', 'Event']]:
        """返回所有wait-post对（可能的同步关系）
        
        查找所有满足 post happens-before wait 的事件对。
        
        Returns:
            List of (post_event, wait_event) tuples
            
        Example:
            >>> for post, wait in sem.wait_post_pairs():
            ...     print(f"Producer: {post.location}")
            ...     print(f"Consumer: {wait.location}")
        """
        pairs = []
        for post in self.sem.post_events:
            for wait in self.sem.wait_events:
                # 检查是否有HB关系
                if self.ccpg.happens_before(post, wait):
                    pairs.append((post, wait))
        return pairs
    
    def producer_consumer_pattern(self) -> Dict[str, List['Event']]:
        """识别生产者-消费者模式
        
        识别使用此信号量进行同步的生产者和消费者事件。
        
        Returns:
            字典，包含 'producers' 和 'consumers' 键
            
        Example:
            >>> pattern = sem.producer_consumer_pattern()
            >>> print(f"Producers: {len(pattern['producers'])}")
            >>> print(f"Consumers: {len(pattern['consumers'])}")
        """
        producers = []
        consumers = []
        
        # 简化的识别：如果post在wait之前，则post是生产者，wait是消费者
        for post in self.sem.post_events:
            has_consumer = False
            for wait in self.sem.wait_events:
                if self.ccpg.happens_before(post, wait):
                    if post not in producers:
                        producers.append(post)
                    if wait not in consumers:
                        consumers.append(wait)
                    has_consumer = True
            
            # 如果post没有对应的consumer，可能是错误模式
            if not has_consumer and post not in producers:
                # 仍然算作生产者，但可能是孤立的
                producers.append(post)
        
        # 检查孤立的consumers（没有producer）
        for wait in self.sem.wait_events:
            if wait not in consumers:
                consumers.append(wait)
        
        return {
            "producers": producers,
            "consumers": consumers,
        }
    
    def is_binary(self) -> bool:
        """是否为二元信号量（初始值为1）
        
        Returns:
            如果初始值为1则返回True
        """
        return self.sem.is_binary()
    
    def is_counting(self) -> bool:
        """是否为计数信号量（初始值>1）
        
        Returns:
            如果初始值大于1则返回True
        """
        return self.sem.is_counting()
    
    def stats(self) -> Dict[str, Any]:
        """信号量的统计信息
        
        Returns:
            包含统计信息的字典
        """
        threads_wait = set(e.thread.id for e in self.sem.wait_events if e.thread)
        threads_post = set(e.thread.id for e in self.sem.post_events if e.thread)
        
        return {
            "name": self.sem.name,
            "initial_value": self.sem.initial_value,
            "type": "binary" if self.is_binary() else "counting",
            "waits": len(self.sem.wait_events),
            "posts": len(self.sem.post_events),
            "wait_threads": len(threads_wait),
            "post_threads": len(threads_post),
            "wait_post_pairs": len(self.wait_post_pairs()),
        }


class BarrierWrapper:
    """屏障的DSL包装器
    
    提供屏障的语义化查询接口。
    
    Example:
        >>> barrier = q.barrier("sync_barrier")
        >>> phases = barrier.phases()
        >>> stats = barrier.stats()
    """
    
    def __init__(self, barrier: 'Barrier', ccpg: 'CCPG'):
        self.barrier = barrier
        self.ccpg = ccpg
    
    def waits(self) -> EventQuery:
        """所有wait操作
        
        Returns:
            EventQuery对象，包含所有barrier wait事件
        """
        all_waits = self.barrier.get_all_waits()
        return EventQuery(self.ccpg, all_waits)
    
    def phases(self) -> Dict[int, List['Event']]:
        """返回各个阶段的wait事件
        
        Returns:
            字典，键为phase编号，值为该phase的wait事件列表
        """
        return dict(self.barrier.wait_events_by_phase)
    
    def stats(self) -> Dict[str, Any]:
        """屏障的统计信息
        
        Returns:
            包含统计信息的字典
        """
        all_waits = self.barrier.get_all_waits()
        threads = set(e.thread.id for e in all_waits if e.thread)
        
        return {
            "name": self.barrier.name,
            "expected_participants": self.barrier.participant_count,
            "total_waits": len(all_waits),
            "phases": len(self.barrier.wait_events_by_phase),
            "actual_threads": len(threads),
        }


class CondVarWrapper:
    """条件变量的DSL包装器
    
    提供条件变量的语义化查询接口。
    
    Example:
        >>> cond = q.condition_variable("work_cond")
        >>> pairs = cond.wait_signal_pairs()
        >>> stats = cond.stats()
    """
    
    def __init__(self, condvar: 'ConditionVariable', ccpg: 'CCPG'):
        self.cond = condvar
        self.ccpg = ccpg
    
    def waits(self) -> EventQuery:
        """所有wait操作
        
        Returns:
            EventQuery对象，包含所有cond_wait事件
        """
        return EventQuery(self.ccpg, self.cond.wait_events)
    
    def signals(self) -> EventQuery:
        """所有signal操作
        
        Returns:
            EventQuery对象，包含所有cond_signal事件
        """
        return EventQuery(self.ccpg, self.cond.signal_events)
    
    def broadcasts(self) -> EventQuery:
        """所有broadcast操作
        
        Returns:
            EventQuery对象，包含所有cond_broadcast事件
        """
        return EventQuery(self.ccpg, self.cond.broadcast_events)
    
    def wait_signal_pairs(self) -> List[Tuple['Event', 'Event']]:
        """返回所有wait-signal/broadcast对
        
        Returns:
            List of (signal/broadcast_event, wait_event) tuples
        """
        pairs = []
        
        # signal → wait
        for signal in self.cond.signal_events:
            for wait in self.cond.wait_events:
                if self.ccpg.happens_before(signal, wait):
                    pairs.append((signal, wait))
        
        # broadcast → wait
        for broadcast in self.cond.broadcast_events:
            for wait in self.cond.wait_events:
                if self.ccpg.happens_before(broadcast, wait):
                    pairs.append((broadcast, wait))
        
        return pairs
    
    def stats(self) -> Dict[str, Any]:
        """条件变量的统计信息
        
        Returns:
            包含统计信息的字典
        """
        threads_wait = set(e.thread.id for e in self.cond.wait_events if e.thread)
        threads_signal = set(e.thread.id for e in self.cond.signal_events if e.thread)
        threads_broadcast = set(e.thread.id for e in self.cond.broadcast_events if e.thread)
        
        return {
            "name": self.cond.name,
            "waits": len(self.cond.wait_events),
            "signals": len(self.cond.signal_events),
            "broadcasts": len(self.cond.broadcast_events),
            "wait_threads": len(threads_wait),
            "signal_threads": len(threads_signal),
            "broadcast_threads": len(threads_broadcast),
            "wait_signal_pairs": len(self.wait_signal_pairs()),
        }

