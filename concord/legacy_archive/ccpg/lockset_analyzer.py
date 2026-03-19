"""
锁集分析器

计算每个事件执行时持有的锁集合
"""

from typing import List, Dict, Set
from collections import defaultdict

from .event import Event, EventType
from .thread import Thread, Lock, Semaphore, Barrier, ConditionVariable
from .ccpg import CCPG


class LocksetAnalyzer:
    """锁集分析器
    
    主要功能：
    1. 识别所有锁对象
    2. 配对lock/unlock操作
    3. 计算每个事件的锁集（过程内分析）
    4. 传播锁集到调用的函数（简化版本）
    """
    
    def __init__(self, ccpg: CCPG):
        self.ccpg = ccpg
        self.locks: Dict[str, Lock] = {}
        self.semaphores: Dict[str, Semaphore] = {}
        self.barriers: Dict[str, Barrier] = {}
        self.condition_variables: Dict[str, ConditionVariable] = {}
    
    def analyze(self):
        """执行锁集分析"""
        print("开始锁集分析...")
        
        # 1. 识别所有同步对象
        self._identify_sync_objects()
        
        # 2. 对每个线程进行锁集分析
        for thread in self.ccpg.threads:
            self._analyze_thread_lockset(thread)
        
        print(f"锁集分析完成")
        print(f"  锁: {len(self.locks)}")
        print(f"  信号量: {len(self.semaphores)}")
        print(f"  屏障: {len(self.barriers)}")
        print(f"  条件变量: {len(self.condition_variables)}")
    
    def _identify_sync_objects(self):
        """识别所有同步对象"""
        print("  识别同步对象...")
        
        # 识别锁
        self._identify_locks()
        
        # 识别信号量
        self._identify_semaphores()
        
        # 识别屏障
        self._identify_barriers()
        
        # 识别条件变量
        self._identify_condition_variables()
    
    def _identify_locks(self):
        """识别锁对象"""
        # 收集所有锁操作
        lock_ops = {}
        
        # Mutex
        mutex_locks = self.ccpg.get_events_by_type(EventType.MUTEX_LOCK)
        mutex_unlocks = self.ccpg.get_events_by_type(EventType.MUTEX_UNLOCK)
        mutex_trylocks = self.ccpg.get_events_by_type(EventType.MUTEX_TRYLOCK)
        
        # RWLock
        rwlock_rdlocks = self.ccpg.get_events_by_type(EventType.RWLOCK_RDLOCK)
        rwlock_wrlocks = self.ccpg.get_events_by_type(EventType.RWLOCK_WRLOCK)
        rwlock_unlocks = self.ccpg.get_events_by_type(EventType.RWLOCK_UNLOCK)
        
        # Spin Lock
        spin_locks = self.ccpg.get_events_by_type(EventType.SPIN_LOCK)
        spin_unlocks = self.ccpg.get_events_by_type(EventType.SPIN_UNLOCK)
        
        all_lock_events = (mutex_locks + mutex_unlocks + mutex_trylocks +
                          rwlock_rdlocks + rwlock_wrlocks + rwlock_unlocks +
                          spin_locks + spin_unlocks)
        
        # 按锁名分组
        locks_by_name = defaultdict(lambda: {'acquires': [], 'releases': [], 'trylocks': []})
        
        for event in all_lock_events:
            if not event.target:
                continue
            
            lock_name = event.target
            
            if event.type in [EventType.MUTEX_LOCK, EventType.RWLOCK_RDLOCK, 
                              EventType.RWLOCK_WRLOCK, EventType.SPIN_LOCK]:
                locks_by_name[lock_name]['acquires'].append(event)
            
            elif event.type in [EventType.MUTEX_UNLOCK, EventType.RWLOCK_UNLOCK, 
                               EventType.SPIN_UNLOCK]:
                locks_by_name[lock_name]['releases'].append(event)
            
            elif event.type in [EventType.MUTEX_TRYLOCK, EventType.RWLOCK_TRYRDLOCK,
                               EventType.RWLOCK_TRYWRLOCK]:
                locks_by_name[lock_name]['trylocks'].append(event)
        
        # 创建Lock对象
        for lock_name, ops in locks_by_name.items():
            lock_id = f"lock_{len(self.locks)}"
            lock = Lock(lock_id, lock_name)
            
            for event in ops['acquires']:
                lock.add_acquire(event)
            for event in ops['releases']:
                lock.add_release(event)
            for event in ops['trylocks']:
                lock.add_trylock(event)
            
            self.locks[lock_name] = lock
            self.ccpg.add_lock(lock)
    
    def _identify_semaphores(self):
        """识别信号量对象"""
        waits = self.ccpg.get_events_by_type(EventType.SEM_WAIT)
        posts = self.ccpg.get_events_by_type(EventType.SEM_POST)
        inits = self.ccpg.get_events_by_type(EventType.SEM_INIT)
        
        # 按信号量名分组
        sems_by_name = defaultdict(lambda: {'waits': [], 'posts': [], 'init': None})
        
        for event in waits + posts + inits:
            if not event.target:
                continue
            
            sem_name = event.target
            
            if event.type == EventType.SEM_WAIT:
                sems_by_name[sem_name]['waits'].append(event)
            elif event.type == EventType.SEM_POST:
                sems_by_name[sem_name]['posts'].append(event)
            elif event.type == EventType.SEM_INIT:
                sems_by_name[sem_name]['init'] = event
        
        # 创建Semaphore对象
        for sem_name, ops in sems_by_name.items():
            sem_id = f"sem_{len(self.semaphores)}"
            
            # 获取初始值
            initial_value = 1
            if ops['init'] and hasattr(ops['init'], 'initial_value'):
                initial_value = ops['init'].initial_value
            
            semaphore = Semaphore(sem_id, sem_name, initial_value)
            
            for event in ops['waits']:
                semaphore.add_wait(event)
            for event in ops['posts']:
                semaphore.add_post(event)
            
            self.semaphores[sem_name] = semaphore
            self.ccpg.add_semaphore(semaphore)
    
    def _identify_barriers(self):
        """识别屏障对象"""
        waits = self.ccpg.get_events_by_type(EventType.BARRIER_WAIT)
        inits = self.ccpg.get_events_by_type(EventType.BARRIER_INIT)
        
        # 按屏障名分组
        barriers_by_name = defaultdict(lambda: {'waits': [], 'init': None})
        
        for event in waits + inits:
            if not event.target:
                continue
            
            barrier_name = event.target
            
            if event.type == EventType.BARRIER_WAIT:
                barriers_by_name[barrier_name]['waits'].append(event)
            elif event.type == EventType.BARRIER_INIT:
                barriers_by_name[barrier_name]['init'] = event
        
        # 创建Barrier对象
        for barrier_name, ops in barriers_by_name.items():
            barrier_id = f"barrier_{len(self.barriers)}"
            
            # 获取参与线程数
            participant_count = 0
            if ops['init'] and hasattr(ops['init'], 'participant_count'):
                participant_count = ops['init'].participant_count
            
            barrier = Barrier(barrier_id, barrier_name, participant_count)
            
            for event in ops['waits']:
                barrier.add_wait(event)
            
            self.barriers[barrier_name] = barrier
            self.ccpg.add_barrier(barrier)
    
    def _identify_condition_variables(self):
        """识别条件变量对象"""
        waits = self.ccpg.get_events_by_type(EventType.COND_WAIT)
        signals = self.ccpg.get_events_by_type(EventType.COND_SIGNAL)
        broadcasts = self.ccpg.get_events_by_type(EventType.COND_BROADCAST)
        
        # 按条件变量名分组
        condvars_by_name = defaultdict(lambda: {'waits': [], 'signals': [], 'broadcasts': []})
        
        for event in waits + signals + broadcasts:
            if not event.target:
                continue
            
            condvar_name = event.target
            
            if event.type == EventType.COND_WAIT:
                condvars_by_name[condvar_name]['waits'].append(event)
            elif event.type == EventType.COND_SIGNAL:
                condvars_by_name[condvar_name]['signals'].append(event)
            elif event.type == EventType.COND_BROADCAST:
                condvars_by_name[condvar_name]['broadcasts'].append(event)
        
        # 创建ConditionVariable对象
        for condvar_name, ops in condvars_by_name.items():
            condvar_id = f"condvar_{len(self.condition_variables)}"
            condvar = ConditionVariable(condvar_id, condvar_name)
            
            for event in ops['waits']:
                condvar.add_wait(event)
            for event in ops['signals']:
                condvar.add_signal(event)
            for event in ops['broadcasts']:
                condvar.add_broadcast(event)
            
            self.condition_variables[condvar_name] = condvar
            self.ccpg.add_condition_variable(condvar)
    
    def _is_function_entry(self, node) -> bool:
        """判断节点是否是函数入口
        
        只检查节点类型，不使用启发式（避免误判）
        """
        # 只检查节点类型是否包含Function关键字
        if hasattr(node, 'stmt_type'):
            stmt_type = node.stmt_type
            # 只有明确的FunctionDef相关类型才算函数入口
            if stmt_type in ['FunctionDefStatement', 'FunctionDef', 'MethodDef']:
                return True
        
        return False
    
    def _analyze_thread_lockset(self, thread: Thread):
        """分析线程的锁集
        
        使用数据流分析传播锁集：
        - lock: lockset = lockset ∪ {lock}
        - unlock: lockset = lockset - {lock}
        - 其他: lockset不变
        """
        if not thread.events:
            return
        
        # 按顺序遍历事件
        current_lockset = set()
        
        for event in thread.events:
            # 检查是否是函数入口：如果是，重置锁集
            # 函数入口不应该继承调用者的锁集（除非锁作为参数传递）
            is_function_entry = self._is_function_entry(event.node)
            
            if is_function_entry:
                # 函数入口：重置锁集为空
                current_lockset = set()
                event.lockset = set()
            else:
                # 继承当前锁集
                event.lockset = current_lockset.copy()
            
            # 更新锁集
            if event.type in [EventType.MUTEX_LOCK, EventType.RWLOCK_RDLOCK, 
                              EventType.RWLOCK_WRLOCK, EventType.SPIN_LOCK]:
                # 获取锁
                if event.target:
                    current_lockset.add(event.target)
                    event.lockset = current_lockset.copy()
            
            elif event.type in [EventType.MUTEX_UNLOCK, EventType.RWLOCK_UNLOCK, 
                               EventType.SPIN_UNLOCK]:
                # 释放锁
                if event.target and event.target in current_lockset:
                    current_lockset.discard(event.target)
                    event.lockset = current_lockset.copy()
            
            # 信号量的锁集语义（简化：类似于锁）
            elif event.type == EventType.SEM_WAIT:
                if event.target:
                    current_lockset.add(event.target)
                    event.lockset = current_lockset.copy()
            
            elif event.type == EventType.SEM_POST:
                if event.target and event.target in current_lockset:
                    current_lockset.discard(event.target)
                    event.lockset = current_lockset.copy()

