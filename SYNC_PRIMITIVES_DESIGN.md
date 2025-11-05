# 完整的同步原语和事件模型设计

## 🎯 目标

支持现代并发程序中的**所有主流同步机制**，不仅仅是mutex。

---

## 📋 完整的同步原语分类

### 1. 互斥锁 (Mutex)

**API识别**:
```c
pthread_mutex_lock(&mutex);
pthread_mutex_unlock(&mutex);
pthread_mutex_trylock(&mutex);
std::mutex::lock();
std::mutex::unlock();
std::mutex::try_lock();
```

**事件类型**:
- `MUTEX_LOCK` - 获取锁
- `MUTEX_UNLOCK` - 释放锁
- `MUTEX_TRYLOCK` - 尝试获取锁

**Happens-Before规则**:
```
unlock(m) -HB-> lock(m)  (同一个mutex m)
```

**分析要点**:
- 锁集分析
- 配对lock/unlock
- 检测未配对的锁操作
- 死锁检测（锁顺序）

---

### 2. 信号量 (Semaphore)

**API识别**:
```c
sem_wait(&sem);      // P操作，减1，可能阻塞
sem_post(&sem);      // V操作，加1，唤醒等待者
sem_trywait(&sem);   // 非阻塞P操作
sem_getvalue(&sem, &val);
sem_init(&sem, 0, initial_value);
sem_destroy(&sem);
```

**事件类型**:
- `SEM_WAIT` - P操作（等待/减少）
- `SEM_POST` - V操作（发信号/增加）
- `SEM_TRYWAIT` - 非阻塞P操作
- `SEM_INIT` - 初始化信号量
- `SEM_DESTROY` - 销毁信号量

**Happens-Before规则**:
```
post(s) -HB-> wait(s)  (同一个semaphore s)

注意：信号量的HB关系比mutex更复杂：
- 如果信号量初始值为1，类似于mutex
- 如果初始值>1，可以有多个并发访问
- post可以唤醒任意一个wait，不是FIFO保证
```

**分析要点**:
- 需要追踪信号量的初始值
- 计算信号量的"容量"（最多允许几个线程）
- wait配对post的关系比mutex复杂（多对多）
- 检测信号量的resource leak

**特殊考虑**:
```python
class SemaphoreEvent(Event):
    """信号量事件"""
    
    initial_value: int     # 初始值
    current_capacity: int  # 当前容量（静态分析估计）
    
    # 信号量可以建模为：
    # - 二元信号量(binary, initial=1) ≈ mutex
    # - 计数信号量(counting, initial>1) - 限制并发数
    # - 用于同步的信号量(initial=0) - 顺序控制

def analyze_semaphore_sync(sem_events: List[SemaphoreEvent]):
    """分析信号量同步"""
    init_event = find_init_event(sem_events)
    initial_value = init_event.initial_value if init_event else 1
    
    waits = [e for e in sem_events if e.type == SEM_WAIT]
    posts = [e for e in sem_events if e.type == SEM_POST]
    
    if initial_value == 0:
        # 用于同步：post必须在wait之前
        for post in posts:
            for wait in waits:
                add_hb_edge(post, wait)
    
    elif initial_value == 1:
        # 类似mutex：wait-post配对
        pair_wait_post(waits, posts)
    
    else:
        # 计数信号量：最多initial_value个并发
        model_counting_semaphore(waits, posts, initial_value)
```

---

### 3. 条件变量 (Condition Variable)

**API识别**:
```c
pthread_cond_wait(&cond, &mutex);   // 等待条件，释放mutex
pthread_cond_signal(&cond);         // 唤醒一个等待者
pthread_cond_broadcast(&cond);      // 唤醒所有等待者
pthread_cond_timedwait(&cond, &mutex, &timeout);
std::condition_variable::wait();
std::condition_variable::notify_one();
std::condition_variable::notify_all();
```

**事件类型**:
- `COND_WAIT` - 等待条件
- `COND_SIGNAL` - 唤醒一个
- `COND_BROADCAST` - 唤醒所有
- `COND_TIMEDWAIT` - 超时等待

**Happens-Before规则**:
```
signal(c) -HB-> wait(c)唤醒  (同一个condition variable c)
broadcast(c) -HB-> 所有被唤醒的wait(c)

特殊性：
1. wait时会释放关联的mutex
2. 被唤醒后重新获取mutex
3. 通常与mutex配合使用
```

**分析要点**:
```python
class CondVarEvent(Event):
    """条件变量事件"""
    
    associated_mutex: str  # 关联的mutex
    wait_location: Location  # wait的位置
    signal_location: Location  # signal的位置

def analyze_condvar_pattern(cond_events: List[CondVarEvent]):
    """
    条件变量的典型模式：
    
    生产者：
      lock(mutex)
      produce_data()
      signal(cond)
      unlock(mutex)
    
    消费者：
      lock(mutex)
      while (!condition):
          wait(cond, mutex)  // 释放mutex，等待，重新获取mutex
      consume_data()
      unlock(mutex)
    
    分析要点：
    1. wait会释放mutex -> 允许其他线程执行
    2. signal/broadcast可能唤醒wait -> HB边
    3. 被唤醒后重新竞争mutex
    """
    waits = [e for e in cond_events if e.type == COND_WAIT]
    signals = [e for e in cond_events if e.type in [COND_SIGNAL, COND_BROADCAST]]
    
    for signal in signals:
        for wait in waits:
            # signal可能唤醒wait
            if may_wakeup(signal, wait):
                # signal -HB-> wait之后的代码
                add_hb_edge(signal, wait.next_event)
                
                # 关键：wait会释放mutex
                # 需要在锁集分析中特殊处理
                handle_mutex_release_in_wait(wait)
```

---

### 4. 屏障 (Barrier)

**API识别**:
```c
pthread_barrier_init(&barrier, NULL, count);  // count个线程同步
pthread_barrier_wait(&barrier);               // 等待所有线程到达
pthread_barrier_destroy(&barrier);
```

**事件类型**:
- `BARRIER_INIT` - 初始化屏障（指定同步线程数）
- `BARRIER_WAIT` - 等待屏障
- `BARRIER_DESTROY` - 销毁屏障

**Happens-Before规则**:
```
对于n个线程的barrier：
所有n个wait之前的操作 -HB-> 所有n个wait之后的操作

即：barrier是一个全局同步点
```

**分析要点**:
```python
class BarrierEvent(Event):
    """屏障事件"""
    
    participant_count: int  # 参与线程数
    barrier_id: str         # 屏障标识
    phase: int             # 第几轮（barrier可以重用）

def analyze_barrier_sync(barrier_events: List[BarrierEvent]):
    """
    屏障同步的特点：
    1. 所有参与线程必须都到达barrier_wait
    2. 到达屏障前的所有操作 -HB-> 离开屏障后的所有操作
    3. 屏障可以重用（多轮同步）
    
    Example:
      Thread 1:  a = 1;  barrier_wait(&b);  read(b_var);
      Thread 2:  b_var = 2;  barrier_wait(&b);  read(a);
    
    保证：a=1 -HB-> read(a), b_var=2 -HB-> read(b_var)
    """
    # 按屏障分组
    barriers = group_by_barrier_id(barrier_events)
    
    for barrier_id, events in barriers.items():
        waits = [e for e in events if e.type == BARRIER_WAIT]
        
        # 按phase分组（如果在循环中）
        phases = group_by_phase(waits)
        
        for phase, wait_events in phases.items():
            # 添加HB边：每个wait之前 -HB-> 每个wait之后
            for wait1 in wait_events:
                for wait2 in wait_events:
                    # wait1之前的代码 -HB-> wait2之后的代码
                    add_hb_edge(wait1.prev_event, wait2.next_event)
```

---

### 5. 读写锁 (Read-Write Lock)

**API识别**:
```c
pthread_rwlock_rdlock(&rwlock);   // 获取读锁（共享锁）
pthread_rwlock_wrlock(&rwlock);   // 获取写锁（排他锁）
pthread_rwlock_unlock(&rwlock);   // 释放锁
pthread_rwlock_tryrdlock(&rwlock);
pthread_rwlock_trywrlock(&rwlock);
```

**事件类型**:
- `RWLOCK_READ_LOCK` - 获取读锁
- `RWLOCK_WRITE_LOCK` - 获取写锁
- `RWLOCK_UNLOCK` - 释放锁

**Happens-Before规则**:
```
write_unlock(rw) -HB-> read_lock(rw)
write_unlock(rw) -HB-> write_lock(rw)
read_unlock(rw) -HB-> write_lock(rw)

注意：多个read_lock可以并发！
```

**分析要点**:
```python
class RWLockEvent(Event):
    """读写锁事件"""
    
    lock_mode: str  # "read" or "write"
    rwlock_id: str

def analyze_rwlock_sync(rwlock_events: List[RWLockEvent]):
    """
    读写锁的特殊性：
    1. 多个读者可以并发访问
    2. 写者是排他的
    3. 读写冲突、写写冲突需要同步
    
    数据竞争检测时：
    - 如果两个读操作，即使没有锁也没有race
    - 读写、写写操作需要被同一个rwlock保护
    """
    read_locks = [e for e in rwlock_events if e.lock_mode == "read"]
    write_locks = [e for e in rwlock_events if e.lock_mode == "write"]
    unlocks = [e for e in rwlock_events if e.type == RWLOCK_UNLOCK]
    
    # 写操作之间必须有HB关系
    for i, write1 in enumerate(write_locks):
        for write2 in write_locks[i+1:]:
            # 找到中间的unlock
            unlock = find_unlock_between(write1, write2)
            if unlock:
                add_hb_edge(unlock, write2)
    
    # 读操作可以并发，除非被写操作分隔
    # ...
```

---

### 6. 原子操作 (Atomic Operations)

**API识别**:
```c
// C11 atomics
atomic_load(&atomic_var);
atomic_store(&atomic_var, value);
atomic_fetch_add(&atomic_var, 1);
atomic_compare_exchange_strong(&atomic_var, &expected, desired);

// C++ atomics
std::atomic<int> x;
x.load(std::memory_order_seq_cst);
x.store(42, std::memory_order_release);
x.fetch_add(1, std::memory_order_acq_rel);

// GCC builtins
__sync_fetch_and_add(&var, 1);
__atomic_load_n(&var, __ATOMIC_SEQ_CST);
```

**事件类型**:
- `ATOMIC_LOAD` - 原子读
- `ATOMIC_STORE` - 原子写
- `ATOMIC_RMW` - 原子读-改-写（fetch_add等）
- `ATOMIC_CAS` - 原子比较交换

**内存序参数**:
```c
memory_order_relaxed   - 最弱，无同步
memory_order_acquire   - 获取语义
memory_order_release   - 释放语义
memory_order_acq_rel   - 获取+释放
memory_order_seq_cst   - 顺序一致（最强）
```

**Happens-Before规则**:
```
release_store(x) -HB-> acquire_load(x)  (同一个原子变量x)

更复杂的内存模型：
- seq_cst: 全局顺序
- acq_rel: 获取-释放链
- relaxed: 无同步（但保证原子性）
```

**分析要点**:
```python
class AtomicEvent(Event):
    """原子操作事件"""
    
    memory_order: str  # relaxed, acquire, release, acq_rel, seq_cst
    operation: str     # load, store, rmw, cas
    atomic_var: str    # 原子变量名

def analyze_atomic_sync(atomic_events: List[AtomicEvent]):
    """
    原子操作的同步：
    1. 根据memory_order建立HB关系
    2. release-acquire配对
    3. seq_cst的全局顺序
    
    Example:
      Thread 1: atomic_store(&flag, 1, release);  // A
                data = 42;                         // B
      
      Thread 2: if (atomic_load(&flag, acquire)) { // C
                    use(data);                      // D
                }
    
    HB关系: A -HB-> C (release-acquire)
           B -HB-> A (program order)
           C -HB-> D (program order)
    因此: B -HB-> D (传递性)
    保证: data的写 happens-before data的读
    """
    stores = [e for e in atomic_events if e.operation in ["store", "rmw"]]
    loads = [e for e in atomic_events if e.operation in ["load", "rmw"]]
    
    for store in stores:
        if store.memory_order in ["release", "acq_rel", "seq_cst"]:
            for load in loads:
                if load.memory_order in ["acquire", "acq_rel", "seq_cst"]:
                    if store.atomic_var == load.atomic_var:
                        # release-acquire pair
                        add_hb_edge(store, load)
```

---

### 7. 循环等待 (Busy Waiting / Spin Lock)

**模式识别**:
```c
// Spin lock pattern
while (atomic_flag_test_and_set(&flag)) {
    // busy wait
}

// Busy waiting for condition
while (!ready) {
    // spin
}

// Custom spin lock
void spin_lock(int *lock) {
    while (__sync_lock_test_and_set(lock, 1)) {
        while (*lock) {
            // spin
        }
    }
}
```

**事件类型**:
- `SPIN_WAIT` - 循环等待
- `SPIN_LOCK` - 自旋锁获取
- `SPIN_UNLOCK` - 自旋锁释放

**识别算法**:
```python
def identify_busy_waiting(cpg: CPG) -> List[SpinEvent]:
    """
    识别循环等待模式：
    1. 找到循环节点
    2. 检查循环体是否包含：
       - 读取共享变量
       - 没有阻塞调用（如sleep）
       - 退出条件依赖共享变量
    3. 循环内没有函数调用（或只有原子操作）
    """
    spin_events = []
    
    for loop_node in cpg.get_nodes_by_type("LOOP"):
        loop_body = get_loop_body(loop_node)
        
        # 检查是否为busy waiting
        if is_busy_waiting_pattern(loop_body):
            # 提取等待的变量
            wait_var = extract_wait_variable(loop_node)
            
            spin_event = SpinEvent(
                type=EventType.SPIN_WAIT,
                node=loop_node,
                target=wait_var,
                location=extract_location(loop_node)
            )
            spin_events.append(spin_event)
    
    return spin_events

def is_busy_waiting_pattern(loop_body: List[Node]) -> bool:
    """
    判断是否为busy waiting：
    1. 循环体很小（通常<5个语句）
    2. 包含共享变量读取
    3. 没有阻塞调用（sleep, wait等）
    4. 可能包含原子操作或volatile读
    """
    if len(loop_body) > 10:
        return False
    
    has_shared_read = False
    has_blocking_call = False
    
    for node in loop_body:
        signature = node.get_signature().lower()
        
        # 检查阻塞调用
        if any(blocking in signature for blocking in 
               ['sleep', 'wait', 'recv', 'read', 'accept']):
            has_blocking_call = True
        
        # 检查共享变量读取
        if 'volatile' in signature or 'atomic' in signature:
            has_shared_read = True
    
    return has_shared_read and not has_blocking_call
```

**Happens-Before规则**:
```
spin_unlock(var) -HB-> spin_wait(var)的退出

即：写入使得等待退出的值 -HB-> 读取到这个值
```

**分析要点**:
```python
class SpinLockAnalyzer:
    """自旋锁分析器"""
    
    def analyze_spin_synchronization(self, spin_events: List[SpinEvent]):
        """
        自旋锁的特点：
        1. 通过不断轮询共享变量来等待
        2. 不涉及操作系统调度
        3. 适合短期等待
        
        同步关系：
        - 写入等待变量 -HB-> 读取到新值并退出循环
        - 类似于release-acquire语义
        """
        for spin_wait in spin_events:
            # 找到所有可能让spin退出的写操作
            writes = self.find_writes_to_var(spin_wait.target)
            
            for write in writes:
                # 写操作 -HB-> spin退出后的代码
                add_hb_edge(write, spin_wait.exit_event)
```

---

### 8. 其他同步机制

#### 8.1 内存屏障 (Memory Fence)

```c
__sync_synchronize();           // GCC full barrier
std::atomic_thread_fence(std::memory_order_seq_cst);
asm volatile("mfence" ::: "memory");  // x86 memory fence
```

**事件类型**: `MEMORY_FENCE`

**作用**: 确保屏障前的所有内存操作 -HB-> 屏障后的所有内存操作

#### 8.2 Once初始化

```c
pthread_once(&once_control, init_function);
std::call_once(once_flag, init_function);
```

**事件类型**: `ONCE_INIT`

**作用**: 保证init_function只执行一次，且 init完成 -HB-> 所有其他调用

#### 8.3 线程本地存储 (Thread Local Storage)

```c
__thread int tls_var;           // GCC
thread_local int tls_var;       // C++11
pthread_setspecific(key, value);
```

**特点**: 每个线程有自己的副本，不需要同步

---

## 🎨 完整的事件类型枚举

```python
class EventType(Enum):
    """完整的并发事件类型"""
    
    # ===== 线程管理 =====
    THREAD_CREATE = "thread_create"       # 线程创建
    THREAD_EXIT = "thread_exit"           # 线程退出
    THREAD_JOIN = "thread_join"           # 线程汇合
    THREAD_DETACH = "thread_detach"       # 线程分离
    
    # ===== 互斥锁 =====
    MUTEX_LOCK = "mutex_lock"             # 获取mutex
    MUTEX_UNLOCK = "mutex_unlock"         # 释放mutex
    MUTEX_TRYLOCK = "mutex_trylock"       # 尝试获取mutex
    MUTEX_INIT = "mutex_init"             # 初始化mutex
    MUTEX_DESTROY = "mutex_destroy"       # 销毁mutex
    
    # ===== 信号量 =====
    SEM_WAIT = "sem_wait"                 # P操作
    SEM_POST = "sem_post"                 # V操作
    SEM_TRYWAIT = "sem_trywait"           # 非阻塞P操作
    SEM_INIT = "sem_init"                 # 初始化信号量
    SEM_DESTROY = "sem_destroy"           # 销毁信号量
    
    # ===== 条件变量 =====
    COND_WAIT = "cond_wait"               # 等待条件
    COND_SIGNAL = "cond_signal"           # 唤醒一个
    COND_BROADCAST = "cond_broadcast"     # 唤醒所有
    COND_TIMEDWAIT = "cond_timedwait"     # 超时等待
    COND_INIT = "cond_init"               # 初始化条件变量
    COND_DESTROY = "cond_destroy"         # 销毁条件变量
    
    # ===== 屏障 =====
    BARRIER_INIT = "barrier_init"         # 初始化屏障
    BARRIER_WAIT = "barrier_wait"         # 等待屏障
    BARRIER_DESTROY = "barrier_destroy"   # 销毁屏障
    
    # ===== 读写锁 =====
    RWLOCK_RDLOCK = "rwlock_rdlock"       # 获取读锁
    RWLOCK_WRLOCK = "rwlock_wrlock"       # 获取写锁
    RWLOCK_UNLOCK = "rwlock_unlock"       # 释放读写锁
    RWLOCK_TRYRDLOCK = "rwlock_tryrdlock" # 尝试读锁
    RWLOCK_TRYWRLOCK = "rwlock_trywrlock" # 尝试写锁
    
    # ===== 原子操作 =====
    ATOMIC_LOAD = "atomic_load"           # 原子读
    ATOMIC_STORE = "atomic_store"         # 原子写
    ATOMIC_RMW = "atomic_rmw"             # 读-改-写
    ATOMIC_CAS = "atomic_cas"             # 比较交换
    ATOMIC_FENCE = "atomic_fence"         # 内存屏障
    
    # ===== 自旋锁/循环等待 =====
    SPIN_LOCK = "spin_lock"               # 自旋锁获取
    SPIN_UNLOCK = "spin_unlock"           # 自旋锁释放
    SPIN_WAIT = "spin_wait"               # 循环等待
    
    # ===== 内存操作 =====
    MEMORY_READ = "memory_read"           # 内存读
    MEMORY_WRITE = "memory_write"         # 内存写
    MEMORY_ALLOC = "memory_alloc"         # 内存分配
    MEMORY_FREE = "memory_free"           # 内存释放
    
    # ===== 其他 =====
    ONCE_INIT = "once_init"               # Once初始化
    FUNCTION_CALL = "function_call"       # 函数调用
    FUNCTION_RETURN = "function_return"   # 函数返回
```

---

## 🔨 扩展的EventExtractor实现

```python
class ExtendedEventExtractor:
    """扩展的事件提取器 - 支持所有同步原语"""
    
    # API模式定义
    API_PATTERNS = {
        # Mutex
        'pthread_mutex_lock': EventType.MUTEX_LOCK,
        'pthread_mutex_unlock': EventType.MUTEX_UNLOCK,
        'pthread_mutex_trylock': EventType.MUTEX_TRYLOCK,
        'std::mutex::lock': EventType.MUTEX_LOCK,
        'std::mutex::unlock': EventType.MUTEX_UNLOCK,
        
        # Semaphore
        'sem_wait': EventType.SEM_WAIT,
        'sem_post': EventType.SEM_POST,
        'sem_trywait': EventType.SEM_TRYWAIT,
        'sem_init': EventType.SEM_INIT,
        
        # Condition Variable
        'pthread_cond_wait': EventType.COND_WAIT,
        'pthread_cond_signal': EventType.COND_SIGNAL,
        'pthread_cond_broadcast': EventType.COND_BROADCAST,
        'pthread_cond_timedwait': EventType.COND_TIMEDWAIT,
        
        # Barrier
        'pthread_barrier_init': EventType.BARRIER_INIT,
        'pthread_barrier_wait': EventType.BARRIER_WAIT,
        'pthread_barrier_destroy': EventType.BARRIER_DESTROY,
        
        # Read-Write Lock
        'pthread_rwlock_rdlock': EventType.RWLOCK_RDLOCK,
        'pthread_rwlock_wrlock': EventType.RWLOCK_WRLOCK,
        'pthread_rwlock_unlock': EventType.RWLOCK_UNLOCK,
        
        # Atomic Operations
        'atomic_load': EventType.ATOMIC_LOAD,
        'atomic_store': EventType.ATOMIC_STORE,
        'atomic_fetch_add': EventType.ATOMIC_RMW,
        'atomic_fetch_sub': EventType.ATOMIC_RMW,
        'atomic_compare_exchange': EventType.ATOMIC_CAS,
        '__sync_fetch_and_add': EventType.ATOMIC_RMW,
        '__atomic_load': EventType.ATOMIC_LOAD,
        
        # Spin Lock
        'spin_lock': EventType.SPIN_LOCK,
        'spin_unlock': EventType.SPIN_UNLOCK,
        
        # Once
        'pthread_once': EventType.ONCE_INIT,
        'std::call_once': EventType.ONCE_INIT,
        
        # Thread
        'pthread_create': EventType.THREAD_CREATE,
        'pthread_join': EventType.THREAD_JOIN,
        'pthread_detach': EventType.THREAD_DETACH,
        
        # Memory
        'malloc': EventType.MEMORY_ALLOC,
        'free': EventType.MEMORY_FREE,
        'new': EventType.MEMORY_ALLOC,
        'delete': EventType.MEMORY_FREE,
    }
    
    def extract_events(self, cpg: CPG) -> List[Event]:
        """提取所有事件"""
        events = []
        
        # 1. 提取API调用事件
        api_events = self._extract_api_events(cpg)
        events.extend(api_events)
        
        # 2. 提取循环等待事件
        spin_events = self._extract_spin_wait_events(cpg)
        events.extend(spin_events)
        
        # 3. 提取内存访问事件（用于数据竞争检测）
        memory_events = self._extract_memory_access_events(cpg)
        events.extend(memory_events)
        
        return events
    
    def _extract_api_events(self, cpg: CPG) -> List[Event]:
        """提取API调用事件"""
        events = []
        
        for node in cpg.get_all_nodes():
            signature = node.get_signature()
            
            # 匹配API模式
            for api_pattern, event_type in self.API_PATTERNS.items():
                if api_pattern in signature:
                    event = self._create_event(node, event_type)
                    events.append(event)
                    break
        
        return events
    
    def _extract_spin_wait_events(self, cpg: CPG) -> List[Event]:
        """提取循环等待事件"""
        spin_events = []
        
        # 识别循环节点
        loop_nodes = [n for n in cpg.get_all_nodes() 
                      if self._is_loop_node(n)]
        
        for loop_node in loop_nodes:
            # 分析循环体
            if self._is_busy_waiting_loop(loop_node):
                event = SpinWaitEvent(
                    id=f"spin_{loop_node.id}",
                    type=EventType.SPIN_WAIT,
                    node=loop_node,
                    location=self._extract_location(loop_node),
                    target=self._extract_wait_variable(loop_node)
                )
                spin_events.append(event)
        
        return spin_events
    
    def _is_busy_waiting_loop(self, loop_node: Node) -> bool:
        """判断是否为busy waiting循环"""
        loop_body = self._get_loop_body(loop_node)
        
        # 特征1：循环体很小
        if len(loop_body) > 10:
            return False
        
        # 特征2：包含共享变量读取
        has_shared_access = False
        has_blocking_call = False
        
        for stmt in loop_body:
            sig = stmt.get_signature().lower()
            
            # 检查是否有阻塞调用
            blocking_apis = ['sleep', 'wait', 'recv', 'read', 'accept']
            if any(api in sig for api in blocking_apis):
                has_blocking_call = True
            
            # 检查是否访问共享变量（启发式）
            if 'volatile' in sig or 'atomic' in sig or '*' in sig:
                has_shared_access = True
        
        return has_shared_access and not has_blocking_call
```

---

## 🎯 不同同步原语的HB关系总结

```python
def build_happens_before_graph(events: List[Event]) -> Dict[Event, Set[Event]]:
    """为所有同步原语构建HB图"""
    hb_graph = defaultdict(set)
    
    # 1. Mutex
    mutex_events = group_by_target([e for e in events 
                                    if e.type in [MUTEX_LOCK, MUTEX_UNLOCK]])
    for mutex_id, mutex_ops in mutex_events.items():
        locks = [e for e in mutex_ops if e.type == MUTEX_LOCK]
        unlocks = [e for e in mutex_ops if e.type == MUTEX_UNLOCK]
        for unlock in unlocks:
            for lock in locks:
                if may_follow(unlock, lock):
                    hb_graph[unlock].add(lock)
    
    # 2. Semaphore
    sem_events = group_by_target([e for e in events 
                                  if e.type in [SEM_WAIT, SEM_POST]])
    for sem_id, sem_ops in sem_events.items():
        waits = [e for e in sem_ops if e.type == SEM_WAIT]
        posts = [e for e in sem_ops if e.type == SEM_POST]
        for post in posts:
            for wait in waits:
                if may_follow(post, wait):
                    hb_graph[post].add(wait)
    
    # 3. Barrier
    barrier_events = [e for e in events if e.type == BARRIER_WAIT]
    barrier_groups = group_by_target(barrier_events)
    for barrier_id, waits in barrier_groups.items():
        # 所有wait之前 -HB-> 所有wait之后
        for wait1 in waits:
            for wait2 in waits:
                prev = wait1.prev_event
                next = wait2.next_event
                if prev and next:
                    hb_graph[prev].add(next)
    
    # 4. Condition Variable
    cond_events = group_by_target([e for e in events 
                                   if e.type in [COND_WAIT, COND_SIGNAL, COND_BROADCAST]])
    for cond_id, cond_ops in cond_events.items():
        waits = [e for e in cond_ops if e.type == COND_WAIT]
        signals = [e for e in cond_ops if e.type in [COND_SIGNAL, COND_BROADCAST]]
        for signal in signals:
            for wait in waits:
                # signal可能唤醒wait
                if signal.type == COND_BROADCAST:
                    # broadcast唤醒所有
                    hb_graph[signal].add(wait.next_event)
                else:
                    # signal唤醒一个（不确定哪个）
                    hb_graph[signal].add(wait.next_event)
    
    # 5. Atomic (release-acquire)
    atomic_events = [e for e in events if e.type in [ATOMIC_LOAD, ATOMIC_STORE]]
    atomic_vars = group_by_target(atomic_events)
    for var, ops in atomic_vars.items():
        stores = [e for e in ops if e.type == ATOMIC_STORE and 
                  e.memory_order in ['release', 'acq_rel', 'seq_cst']]
        loads = [e for e in ops if e.type == ATOMIC_LOAD and 
                 e.memory_order in ['acquire', 'acq_rel', 'seq_cst']]
        for store in stores:
            for load in loads:
                if may_follow(store, load):
                    hb_graph[store].add(load)
    
    # 6. Spin Wait
    spin_events = [e for e in events if e.type == SPIN_WAIT]
    for spin in spin_events:
        # 找到所有写入等待变量的操作
        writes = find_writes_to(spin.target, events)
        for write in writes:
            hb_graph[write].add(spin.exit_event)
    
    return hb_graph
```

---

## 📝 总结

### 支持的同步原语类型

| 同步机制 | 事件类型 | HB关系 | 分析难度 |
|---------|---------|--------|---------|
| Mutex | LOCK, UNLOCK | unlock -HB-> lock | ⭐⭐ 中等 |
| Semaphore | WAIT, POST | post -HB-> wait | ⭐⭐⭐ 较难 |
| Condition Var | WAIT, SIGNAL | signal -HB-> wait | ⭐⭐⭐ 较难 |
| Barrier | WAIT | 全局同步点 | ⭐⭐⭐⭐ 困难 |
| RWLock | RDLOCK, WRLOCK, UNLOCK | 读写分离同步 | ⭐⭐⭐ 较难 |
| Atomic | LOAD, STORE | release -HB-> acquire | ⭐⭐⭐⭐ 困难 |
| Spin Lock | SPIN_WAIT | 写 -HB-> 读到新值 | ⭐⭐⭐⭐⭐ 很难 |

### 关键洞察

1. **不同同步原语有不同的HB语义**
   - Mutex: 严格的互斥
   - Semaphore: 计数型同步
   - Barrier: 全局同步点
   - Atomic: 细粒度的内存序控制

2. **循环等待是隐式同步**
   - 需要通过模式识别来发现
   - 比显式API调用更难分析

3. **原子操作最复杂**
   - 多种内存序
   - 需要理解C++内存模型

4. **组合使用很常见**
   - Mutex + Condition Variable (生产者-消费者)
   - Atomic + Spin Lock (无锁数据结构)
   - Semaphore + Barrier (复杂同步模式)

您觉得这个扩展的事件模型和同步原语分析框架如何？还有什么需要补充的吗？

