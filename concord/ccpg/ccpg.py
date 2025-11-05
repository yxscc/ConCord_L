"""
CCPG (Concurrent Code Property Graph)

CCPG是ConCord的核心数据结构，表示程序的并发执行模型。
它包含：
- 所有并发事件 (Events)
- 所有线程 (Threads)
- 所有同步对象 (Locks, Semaphores, Barriers等)
- Happens-Before关系图
"""

from typing import List, Dict, Set, Optional, Tuple
from collections import defaultdict

from concord.cpg import CPG
from .event import Event, EventType, Location
from .thread import Thread, Lock, Semaphore, Barrier, ConditionVariable
from .parallel_analyzer import ParallelAnalyzer


class CCPG:
    """Concurrent Code Property Graph
    
    CCPG在CPG的基础上增加了并发分析所需的信息：
    - 事件抽象
    - 线程模型
    - Happens-Before关系
    - 同步对象
    
    CCPG提供了丰富的查询接口，是DSL查询引擎的基础。
    """
    
    def __init__(self, cpg: CPG):
        self.cpg = cpg
        
        # ===== 事件 =====
        self.events: List[Event] = []
        self.events_by_id: Dict[str, Event] = {}
        self.events_by_type: Dict[EventType, List[Event]] = defaultdict(list)
        self.events_by_location: Dict[Location, List[Event]] = defaultdict(list)
        
        # ===== 线程 =====
        self.threads: List[Thread] = []
        self.threads_by_id: Dict[str, Thread] = {}
        self.main_thread: Optional[Thread] = None
        
        # ===== 同步对象 =====
        self.locks: Dict[str, Lock] = {}
        self.semaphores: Dict[str, Semaphore] = {}
        self.barriers: Dict[str, Barrier] = {}
        self.condition_variables: Dict[str, ConditionVariable] = {}
        
        # ===== Happens-Before 图 =====
        self.hb_graph: Dict[Event, Set[Event]] = defaultdict(set)
        self._hb_closure_cache: Optional[Dict[Event, Set[Event]]] = None
        
        # ===== 并发关系缓存 =====
        self._concurrent_pairs_cache: Optional[Set[Tuple[Event, Event]]] = None
        self._thread_concurrent_cache: Dict[Tuple[str, str], bool] = {}
        
        # ===== 并发位置分析器（参考ConCodeQL设计）=====
        self.parallel_analyzer: Optional[ParallelAnalyzer] = None
        
        # ===== 统计信息 =====
        self.stats = {
            'total_events': 0,
            'total_threads': 0,
            'total_sync_objects': 0,
            'hb_edges': 0,
        }
    
    # ========== 事件管理 ==========
    
    def add_event(self, event: Event):
        """添加事件"""
        self.events.append(event)
        self.events_by_id[event.id] = event
        self.events_by_type[event.type].append(event)
        self.events_by_location[event.location].append(event)
        self.stats['total_events'] += 1
        
        # 清除缓存
        self._invalidate_caches()
    
    def get_event(self, event_id: str) -> Optional[Event]:
        """根据ID获取事件"""
        return self.events_by_id.get(event_id)
    
    def get_events_by_type(self, event_type: EventType) -> List[Event]:
        """获取指定类型的所有事件"""
        return self.events_by_type.get(event_type, [])
    
    def get_events_at_location(self, location: Location) -> List[Event]:
        """获取指定位置的所有事件"""
        return self.events_by_location.get(location, [])
    
    def get_all_events(self) -> List[Event]:
        """获取所有事件"""
        return self.events
    
    # ========== 线程管理 ==========
    
    def add_thread(self, thread: Thread):
        """添加线程"""
        self.threads.append(thread)
        self.threads_by_id[thread.id] = thread
        
        if thread.is_main_thread():
            self.main_thread = thread
        
        self.stats['total_threads'] += 1
    
    def get_thread(self, thread_id: str) -> Optional[Thread]:
        """根据ID获取线程"""
        return self.threads_by_id.get(thread_id)
    
    def get_all_threads(self) -> List[Thread]:
        """获取所有线程"""
        return self.threads
    
    def get_main_thread(self) -> Optional[Thread]:
        """获取主线程"""
        return self.main_thread
    
    # ========== 同步对象管理 ==========
    
    def add_lock(self, lock: Lock):
        """添加锁"""
        self.locks[lock.name] = lock
        self.stats['total_sync_objects'] += 1
    
    def get_lock(self, lock_name: str) -> Optional[Lock]:
        """获取锁"""
        return self.locks.get(lock_name)
    
    def add_semaphore(self, semaphore: Semaphore):
        """添加信号量"""
        self.semaphores[semaphore.name] = semaphore
        self.stats['total_sync_objects'] += 1
    
    def get_semaphore(self, sem_name: str) -> Optional[Semaphore]:
        """获取信号量"""
        return self.semaphores.get(sem_name)
    
    def add_barrier(self, barrier: Barrier):
        """添加屏障"""
        self.barriers[barrier.name] = barrier
        self.stats['total_sync_objects'] += 1
    
    def get_barrier(self, barrier_name: str) -> Optional[Barrier]:
        """获取屏障"""
        return self.barriers.get(barrier_name)
    
    def add_condition_variable(self, condvar: ConditionVariable):
        """添加条件变量"""
        self.condition_variables[condvar.name] = condvar
        self.stats['total_sync_objects'] += 1
    
    def get_condition_variable(self, condvar_name: str) -> Optional[ConditionVariable]:
        """获取条件变量"""
        return self.condition_variables.get(condvar_name)
    
    # ========== Happens-Before 关系 ==========
    
    def add_hb_edge(self, from_event: Event, to_event: Event):
        """添加happens-before边"""
        self.hb_graph[from_event].add(to_event)
        from_event.add_hb_successor(to_event)
        self.stats['hb_edges'] += 1
        
        # 清除传递闭包缓存
        self._hb_closure_cache = None
        self._concurrent_pairs_cache = None
    
    def happens_before(self, e1: Event, e2: Event) -> bool:
        """判断e1是否happens-before e2
        
        使用传递闭包或BFS/DFS
        """
        if e1 == e2:
            return False
        
        # 方法1: 直接查找（适合稀疏图）
        visited = set()
        queue = [e1]
        
        while queue:
            current = queue.pop(0)
            if current == e2:
                return True
            if current in visited:
                continue
            visited.add(current)
            queue.extend(self.hb_graph.get(current, []))
        
        return False
    
    def get_hb_closure(self, event: Event) -> Set[Event]:
        """获取event的happens-before传递闭包
        
        返回所有happens-before event的事件集合
        """
        closure = set()
        visited = set()
        queue = [event]
        
        while queue:
            current = queue.pop(0)
            if current in visited:
                continue
            visited.add(current)
            
            successors = self.hb_graph.get(current, set())
            closure.update(successors)
            queue.extend(successors)
        
        return closure
    
    # ========== 并发关系判定 ==========
    
    def may_happen_concurrently(self, e1: Event, e2: Event) -> bool:
        """判断两个事件是否可能并发执行
        
        参考ConCodeQL的设计：
        - 不使用全局HB图判定
        - 基于线程对的并发位置范围
        - 考虑fork-join的约束
        """
        # 初始化并发分析器（延迟初始化，在线程分析完成后）
        if self.parallel_analyzer is None:
            self.parallel_analyzer = ParallelAnalyzer(self)
        
        # 使用基于位置的并发判定
        return self.parallel_analyzer.may_events_happen_concurrently(e1, e2)
    
    def may_threads_run_concurrently(self, t1: Thread, t2: Thread) -> bool:
        """判断两个线程是否可能并发运行"""
        if t1 == t2:
            return False
        
        # 检查缓存
        cache_key = (t1.id, t2.id) if t1.id < t2.id else (t2.id, t1.id)
        if cache_key in self._thread_concurrent_cache:
            return self._thread_concurrent_cache[cache_key]
        
        result = self._compute_thread_concurrency(t1, t2)
        self._thread_concurrent_cache[cache_key] = result
        return result
    
    def _compute_thread_concurrency(self, t1: Thread, t2: Thread) -> bool:
        """计算两个线程是否可能并发"""
        # 祖先-后代关系：即使存在 join，也可能在 join 之前并发。
        # 具体事件级不并发由 HB 边判定，这里返回可能并发以提升召回。
        if t1.is_ancestor_of(t2) or t2.is_ancestor_of(t1):
            return True
        
        # 兄弟线程 -> 可能并发
        if t1.is_sibling_of(t2):
            return True
        
        # 无关线程 -> 可能并发
        return True
    
    def get_concurrent_event_pairs(self) -> Set[Tuple[Event, Event]]:
        """获取所有可能并发的事件对"""
        if self._concurrent_pairs_cache is not None:
            return self._concurrent_pairs_cache
        
        pairs = set()
        for i, e1 in enumerate(self.events):
            for e2 in self.events[i+1:]:
                if self.may_happen_concurrently(e1, e2):
                    pairs.add((e1, e2))
        
        self._concurrent_pairs_cache = pairs
        return pairs
    
    # ========== 锁集分析 ==========
    
    def is_protected_by_same_lock(self, e1: Event, e2: Event) -> bool:
        """判断两个事件是否被同一个锁保护"""
        if not e1.lockset or not e2.lockset:
            return False
        
        # 有共同的锁
        return bool(e1.lockset & e2.lockset)
    
    def get_protecting_locks(self, event: Event) -> Set[str]:
        """获取保护某个事件的所有锁"""
        return event.lockset.copy()
    
    # ========== 查询接口（为DSL准备） ==========
    
    def find_events(self, **filters) -> List[Event]:
        """查找满足条件的事件
        
        支持的过滤条件：
        - type: EventType
        - thread: Thread 或 thread_id
        - location: Location
        - is_read: bool
        - is_write: bool
        - target: str
        """
        results = self.events
        
        if 'type' in filters:
            event_type = filters['type']
            results = [e for e in results if e.type == event_type]
        
        if 'thread' in filters:
            thread = filters['thread']
            if isinstance(thread, str):
                thread = self.get_thread(thread)
            results = [e for e in results if e.thread == thread]
        
        if 'location' in filters:
            location = filters['location']
            results = [e for e in results if e.location == location]
        
        if 'is_read' in filters:
            results = [e for e in results if e.is_read == filters['is_read']]
        
        if 'is_write' in filters:
            results = [e for e in results if e.is_write == filters['is_write']]
        
        if 'target' in filters:
            target = filters['target']
            results = [e for e in results if e.target == target]
        
        return results
    
    def find_races(self) -> List[Tuple[Event, Event, str]]:
        """查找所有可能的数据竞争
        
        返回: List[(event1, event2, shared_variable)]
        """
        races = []
        
        # 收集所有内存访问事件
        memory_events = [e for e in self.events if e.is_memory_event()]
        
        # 按变量分组
        accesses_by_var = defaultdict(list)
        for event in memory_events:
            if event.target:
                accesses_by_var[event.target].append(event)
        
        # ===== 关键优化：只检查被多个线程访问的变量 =====
        # 过滤出真正的候选共享变量
        shared_vars = self._identify_shared_variables(accesses_by_var)
        
        print(f"[INFO] 候选共享变量: {len(shared_vars)} 个（从 {len(accesses_by_var)} 个变量中筛选）")
        
        # 调试: 关键变量访问统计（用于定位未命中原因）
        debug_targets = {"bwritten"}
        for t in debug_targets:
            ls = accesses_by_var.get(t, [])
            if ls:
                tids = [e.thread.id if e.thread else "?" for e in ls]
                is_shared = t in shared_vars
                print(f"[DEBUG] var={t} accesses={len(ls)} threads={set(tids)} is_shared={is_shared}")
                # 统计读写
                writes = [e for e in ls if e.is_write]
                reads = [e for e in ls if e.is_read]
                print(f"[DEBUG] var={t} writes={len(writes)} reads={len(reads)}")

        # 检查每个变量的访问（只检查共享变量）
        for var, accesses in accesses_by_var.items():
            # 只检查共享变量
            if var not in shared_vars:
                continue
            for i, e1 in enumerate(accesses):
                for e2 in accesses[i+1:]:
                    # 调试：打印所有bwritten的访问对
                    if var == "bwritten":
                        t1 = e1.thread.id if e1.thread else "?"
                        t2 = e2.thread.id if e2.thread else "?"
                        print(f"[DEBUG] 检查对: {t1}@{e1.location.line} ({'W' if e1.is_write else 'R'}) vs {t2}@{e2.location.line} ({'W' if e2.is_write else 'R'})")
                    
                    # 至少一个是写
                    if not (e1.is_write or e2.is_write):
                        if var == "bwritten":
                            print(f"[DEBUG]   -> 过滤：都是读操作")
                        continue
                    
                    # 可能并发
                    mc = self.may_happen_concurrently(e1, e2)
                    if not mc:
                        if var == "bwritten":
                            t1 = e1.thread.id if e1.thread else "?"
                            t2 = e2.thread.id if e2.thread else "?"
                            print(f"[DEBUG] bwritten filtered by not concurrent: {t1}@{e1.location} vs {t2}@{e2.location}")
                        continue
                    
                    # 不被同一个锁保护
                    same_lock = self.is_protected_by_same_lock(e1, e2)
                    if same_lock:
                        if var == "bwritten":
                            t1 = e1.thread.id if e1.thread else "?"
                            t2 = e2.thread.id if e2.thread else "?"
                            print(f"[DEBUG] bwritten filtered by same lock: {t1}@{e1.location} vs {t2}@{e2.location}")
                        continue
                    
                    if var == "bwritten":
                        t1 = e1.thread.id if e1.thread else "?"
                        t2 = e2.thread.id if e2.thread else "?"
                        print(f"[DEBUG] ✓ RACE bwritten: {t1}@{e1.location} ({'W' if e1.is_write else 'R'}) vs {t2}@{e2.location} ({'W' if e2.is_write else 'R'}), mc={mc}, same_lock={same_lock}")

                    races.append((e1, e2, var))
        
        return races
    
    def find_races_deduplicated(self) -> List[Tuple[Event, Event, str]]:
        """查找数据竞争（去重版本）
        
        去重策略：
        1. 按(file:line, file:line, variable)去重，忽略线程实例
        2. 过滤明显的误报（如局部变量、常量等）
        """
        races = self.find_races()
        
        # 去重
        seen = set()
        unique = []
        
        for e1, e2, var in races:
            # 创建位置键（忽略线程ID）
            loc1 = (e1.location.file, e1.location.line)
            loc2 = (e2.location.file, e2.location.line)
            
            # 规范化顺序
            if loc1 > loc2:
                loc1, loc2 = loc2, loc1
            
            key = (loc1, loc2, var)
            
            if key not in seen:
                seen.add(key)
                unique.append((e1, e2, var))
        
        # 过滤误报
        filtered = self._filter_false_positives(unique)
        
        return filtered
    
    def _identify_shared_variables(self, accesses_by_var: Dict[str, List[Event]]) -> Set[str]:
        """识别候选共享变量
        
        参考ConCodeQL的设计（ThreadCreationTree.cpp:960-994行）：
        1. 全局变量
        2. 被多个线程访问的变量
        3. 线程参数
        
        简化实现：
        - 被2个或更多线程访问的变量
        - 排除明显的局部变量和常量
        """
        shared_vars = set()
        
        for var, accesses in accesses_by_var.items():
            # 快速过滤：明显的局部变量和常量
            if self._is_obviously_not_shared(var):
                continue
            
            # 统计访问该变量的线程数
            threads = set()
            for event in accesses:
                if event.thread:
                    threads.add(event.thread.id)
            
            # 关键条件：被2个或更多线程访问
            if len(threads) >= 2:
                shared_vars.add(var)
        
        return shared_vars
    
    def _is_obviously_not_shared(self, var_name: str) -> bool:
        """判断变量是否明显不是共享变量"""
        # 单字母变量（通常是循环变量）
        if len(var_name) == 1:
            return True
        
        # 常量和标准流
        if var_name in {'NULL', 'stderr', 'stdout', 'stdin', 'argc', 'argv', 
                        'PROGVERSION', 'EOF', 'TRUE', 'FALSE'}:
            return True
        
        # 包含->或*的（复杂表达式，不是简单变量名）
        if '->' in var_name or '*' in var_name or '.' in var_name:
            return True
        
        # 以大写字母开头的（可能是类型名）
        if var_name and var_name[0].isupper() and var_name.isupper():
            return True
        
        return False
    
    def _filter_false_positives(self, races: List[Tuple[Event, Event, str]]) -> List[Tuple[Event, Event, str]]:
        """过滤明显的误报
        
        过滤规则：
        1. 局部变量：单字母变量名（i, j, s等）通常是局部变量
        2. 常量：NULL, stderr, stdout等
        3. 函数指针：通常不会有竞争
        """
        filtered = []
        
        # 黑名单：明显不应该报告的变量
        blacklist = {
            # 单字母变量（通常是局部变量）
            'i', 'j', 'k', 'n', 's', 'c', 'p', 'q', 
            # 常量和标准流
            'NULL', 'stderr', 'stdout', 'stdin',
            # 其他常见非共享变量
            'argc', 'argv', 'PROGVERSION',
        }
        
        for e1, e2, var in races:
            # 过滤黑名单
            if var in blacklist:
                continue
            
            # 过滤单字母变量
            if len(var) == 1:
                continue
            
            # 过滤指针类型（含*或->）
            if '*' in var or '->' in var:
                continue
            
            filtered.append((e1, e2, var))
        
        return filtered
    
    # ========== 统计和调试 ==========
    
    def size(self) -> Tuple[int, int, int, int]:
        """返回CCPG的大小
        
        Returns:
            (events, threads, sync_objects, hb_edges)
        """
        return (
            len(self.events),
            len(self.threads),
            len(self.locks) + len(self.semaphores) + len(self.barriers) + len(self.condition_variables),
            self.stats['hb_edges']
        )
    
    def get_statistics(self) -> Dict:
        """获取详细统计信息"""
        return {
            'events': {
                'total': len(self.events),
                'by_type': {t.value: len(events) for t, events in self.events_by_type.items()},
            },
            'threads': {
                'total': len(self.threads),
                'main': self.main_thread.id if self.main_thread else None,
            },
            'sync_objects': {
                'locks': len(self.locks),
                'semaphores': len(self.semaphores),
                'barriers': len(self.barriers),
                'condition_variables': len(self.condition_variables),
            },
            'happens_before': {
                'edges': self.stats['hb_edges'],
            },
        }
    
    def _invalidate_caches(self):
        """清除所有缓存"""
        self._hb_closure_cache = None
        self._concurrent_pairs_cache = None
    
    def __str__(self):
        events, threads, sync_objs, hb_edges = self.size()
        return f"CCPG[{events} events, {threads} threads, {sync_objs} sync objects, {hb_edges} HB edges]"
    
    def __repr__(self):
        return self.__str__()
