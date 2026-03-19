"""
Happens-Before图构建器

构建事件之间的Happens-Before关系
"""

from typing import List
from .event import Event, EventType
from .thread import Thread
from .ccpg import CCPG


class HappensBeforeBuilder:
    """Happens-Before关系构建器
    
    构建以下类型的HB边：
    1. 程序顺序（同一线程内的顺序）
    2. Fork-Join边（线程创建和汇合）
    3. Lock同步边（unlock -HB-> lock）
    4. Semaphore同步边（post -HB-> wait）
    5. Barrier同步边（全局同步点）
    6. Condition Variable同步边（signal -HB-> wait）
    7. Atomic同步边（release -HB-> acquire）
    """
    
    def __init__(self, ccpg: CCPG):
        self.ccpg = ccpg
    
    def build(self):
        """构建Happens-Before图"""
        print("开始构建Happens-Before关系...")
        
        edge_count_before = self.ccpg.stats['hb_edges']
        
        # 1. 程序顺序边
        self._add_program_order_edges()
        print(f"  添加了程序顺序边")
        
        # 2. Fork-Join边
        self._add_fork_join_edges()
        print(f"  添加了Fork-Join边")
        
        # 2.5. Spawn 边 (处理 work_queue 等通用异步机制)
        self._add_spawn_edges()
        print(f"  添加了通用Spawn边 (work_queue等)")
        
        # 3. Lock同步边
        self._add_lock_synchronization_edges()
        print(f"  添加了Lock同步边")
        
        # 4. Semaphore同步边
        self._add_semaphore_synchronization_edges()
        print(f"  添加了Semaphore同步边")
        
        # 5. Barrier同步边
        self._add_barrier_synchronization_edges()
        print(f"  添加了Barrier同步边")
        
        # 6. Condition Variable同步边
        self._add_condition_variable_edges()
        print(f"  添加了Condition Variable边")
        
        # 7. Atomic同步边
        self._add_atomic_synchronization_edges()
        print(f"  添加了Atomic同步边")
        
        edge_count_after = self.ccpg.stats['hb_edges']
        print(f"HB图构建完成，共添加 {edge_count_after - edge_count_before} 条HB边")
    
    def _add_program_order_edges(self):
        """添加程序顺序边（同一线程内的顺序执行）"""
        for thread in self.ccpg.threads:
            events = thread.events
            for i in range(len(events) - 1):
                e1 = events[i]
                e2 = events[i + 1]
                self.ccpg.add_hb_edge(e1, e2)
    
    def _add_fork_join_edges(self):
        """添加Fork-Join边
        
        规则：
        1. fork -HB-> 子线程的所有事件
        2. 子线程的所有事件 -HB-> join
        """
        for thread in self.ccpg.threads:
            if thread.is_main_thread():
                continue
            
            # fork -HB-> 子线程事件
            if thread.fork_event and thread.events:
                first_child_event = thread.events[0]
                self.ccpg.add_hb_edge(thread.fork_event, first_child_event)
            
            # 子线程事件 -HB-> join
            if thread.join_event and thread.events:
                last_child_event = thread.events[-1]
                self.ccpg.add_hb_edge(last_child_event, thread.join_event)
    
    def _add_spawn_edges(self):
        """添加通用Spawn边 (例如 work_queue)
        
        规则：
        - spawn_event -HB-> 子线程的第一个事件
        这适用于所有被定义为 `category: SPAWN` 的事件。
        """
        for thread in self.ccpg.threads:
            if thread.is_main_thread() or not thread.fork_event or not thread.events:
                continue

            # 检查 fork_event 是否是通用 SPAWN 类型
            is_spawn_event = thread.fork_event.metadata.get('category') == 'SPAWN'
            
            # _add_fork_join_edges 已经处理了 THREAD_CREATE, 这里只处理其他SPAWN
            if is_spawn_event and thread.fork_event.type != EventType.THREAD_CREATE:
                first_child_event = thread.events[0]
                self.ccpg.add_hb_edge(thread.fork_event, first_child_event)

    def _add_lock_synchronization_edges(self):
        """添加锁同步边
        
        规则：unlock(m) -HB-> lock(m) (同一个锁)
        """
        for lock in self.ccpg.locks.values():
            acquires = lock.acquire_events
            releases = lock.release_events
            
            # 简化版本：每个release -HB-> 所有可能跟在后面的acquire
            for release_event in releases:
                for acquire_event in acquires:
                    # 只连接可能的边（不在同一线程，或者顺序正确）
                    if self._may_follow(release_event, acquire_event):
                        self.ccpg.add_hb_edge(release_event, acquire_event)
    
    def _add_semaphore_synchronization_edges(self):
        """添加信号量同步边
        
        规则：post(s) -HB-> wait(s)
        """
        for semaphore in self.ccpg.semaphores.values():
            waits = semaphore.wait_events
            posts = semaphore.post_events
            
            # 简化版本：每个post -HB-> 所有可能的wait
            for post_event in posts:
                for wait_event in waits:
                    if self._may_follow(post_event, wait_event):
                        self.ccpg.add_hb_edge(post_event, wait_event)
    
    def _add_barrier_synchronization_edges(self):
        """添加屏障同步边
        
        规则：对于barrier，所有wait之前的操作 -HB-> 所有wait之后的操作
        """
        for barrier in self.ccpg.barriers.values():
            # 获取所有barrier_wait事件
            wait_events = barrier.get_all_waits()
            
            if len(wait_events) < 2:
                continue
            
            # 为每对wait添加HB边
            # 简化：wait_i之前的事件 -HB-> wait_j之后的事件
            for wait1 in wait_events:
                for wait2 in wait_events:
                    if wait1 != wait2:
                        # 找到wait1的前一个事件
                        prev1 = self._get_previous_event(wait1)
                        # 找到wait2的后一个事件
                        next2 = self._get_next_event(wait2)
                        
                        if prev1 and next2:
                            self.ccpg.add_hb_edge(prev1, next2)
    
    def _add_condition_variable_edges(self):
        """添加条件变量同步边
        
        规则：
        1. signal(c) -HB-> 被唤醒的wait(c)
        2. broadcast(c) -HB-> 所有被唤醒的wait(c)
        """
        for condvar in self.ccpg.condition_variables.values():
            waits = condvar.wait_events
            signals = condvar.signal_events
            broadcasts = condvar.broadcast_events
            
            # signal可能唤醒任意一个wait
            for signal in signals:
                for wait in waits:
                    if self._may_follow(signal, wait):
                        # signal -HB-> wait之后的事件
                        next_event = self._get_next_event(wait)
                        if next_event:
                            self.ccpg.add_hb_edge(signal, next_event)
            
            # broadcast唤醒所有wait
            for broadcast in broadcasts:
                for wait in waits:
                    next_event = self._get_next_event(wait)
                    if next_event:
                        self.ccpg.add_hb_edge(broadcast, next_event)
    
    def _add_atomic_synchronization_edges(self):
        """添加原子操作同步边
        
        规则：release_store(x) -HB-> acquire_load(x)
        """
        # 收集原子操作
        atomic_events = [e for e in self.ccpg.events 
                        if e.type in [EventType.ATOMIC_LOAD, EventType.ATOMIC_STORE, 
                                     EventType.ATOMIC_RMW]]
        
        # 按变量分组
        from collections import defaultdict
        atomics_by_var = defaultdict(list)
        for event in atomic_events:
            if event.target:
                atomics_by_var[event.target].append(event)
        
        # 对每个原子变量
        for var, events in atomics_by_var.items():
            # 找出release store和acquire load
            releases = [e for e in events 
                       if hasattr(e, 'is_release') and e.is_release()]
            acquires = [e for e in events 
                       if hasattr(e, 'is_acquire') and e.is_acquire()]
            
            # 添加HB边
            for release in releases:
                for acquire in acquires:
                    if self._may_follow(release, acquire):
                        self.ccpg.add_hb_edge(release, acquire)
    
    def _may_follow(self, e1: Event, e2: Event) -> bool:
        """判断e2是否可能在e1之后发生
        
        简化版本：
        - 如果在同一线程，检查顺序
        - 如果在不同线程，返回True（可能）
        """
        if e1.thread == e2.thread:
            # 同一线程，检查顺序
            return e1.order < e2.order
        else:
            # 不同线程，可能
            return True
    
    def _get_previous_event(self, event: Event) -> Event:
        """获取事件的前一个事件（在同一线程中）"""
        if not event.thread:
            return None
        
        thread = event.thread
        events = thread.events
        
        try:
            idx = events.index(event)
            if idx > 0:
                return events[idx - 1]
        except ValueError:
            pass
        
        return None
    
    def _get_next_event(self, event: Event) -> Event:
        """获取事件的后一个事件（在同一线程中）"""
        if not event.thread:
            return None
        
        thread = event.thread
        events = thread.events
        
        try:
            idx = events.index(event)
            if idx < len(events) - 1:
                return events[idx + 1]
        except ValueError:
            pass
        
        return None

