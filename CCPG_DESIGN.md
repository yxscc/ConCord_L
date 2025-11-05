# ConCord CCPG 深度设计文档

## 🎯 目标：构建基于事件的并发分析框架

基于对ConCodeQL的深入分析，设计一个轻量级但功能完整的CCPG（Concurrent Code Property Graph）。

---

## 📚 ConCodeQL CCPG 核心概念分析

### 1. 核心数据结构

#### CCPGNode - 并发感知的节点
```cpp
class CCPGNode {
    int id;
    ThreadAPIUtil::TYPE type;          // 节点类型（FORK, ACQUIRE, RELEASE等）
    Node* cpgNode;                      // 对应的CPG节点
    NodeLoc nodeLoc;                    // 位置信息（文件:行号:函数）
    ccpg::Function* function;           // 所属函数
    int controlFlowOrder;               // 控制流顺序
    
    // 并发相关
    std::vector<Lock*> intraProceduralLocks;  // 过程内锁集
    std::unordered_set<Thread*> relevantThreads;  // 相关线程
    const llvm::CallInst* llvmCallInst; // LLVM调用指令（用于别名分析）
};
```

**关键特征**:
- **类型系统**: 不仅仅是语句，还标记了并发语义（FORK, ACQUIRE等）
- **位置信息**: 精确到文件+行号+函数，用于跨上下文分析
- **锁集**: 每个节点维护它持有的锁集合
- **线程关联**: 知道哪些线程可能执行到这个节点

#### Thread - 抽象线程
```cpp
class Thread {
    CCPGNodeSet nodes;              // 线程内的所有节点
    CCPGEdgeSet edges;              // 线程内的所有边
    CCPGNode* forkNode;             // 创建点
    CCPGNode* joinNode;             // 汇合点
    Thread* parent;                 // 父线程
    std::unordered_set<Thread*> children;  // 子线程
    ccpg::Function* threadMainFunction;    // 线程主函数
    TypeToNodeSetMap typeToNodeSet; // 按类型索引节点
    FunctionSet functions;          // 线程执行的所有函数
};
```

**关键功能**:
- 线程创建树（父子关系）
- 线程内的所有节点和边
- 线程的执行范围（从fork到exit/join）
- 支持上下文敏感的位置查询

#### Context - 调用上下文
```cpp
class Context {
    std::vector<CCPGNode*> callStack;  // 调用栈
    
    void push(CCPGNode* node);         // 进入函数调用
    void pop();                        // 退出函数调用
    Context* extend(CCPGNode* node);   // 扩展上下文
};
```

**作用**:
- 上下文敏感的分析
- 区分同一代码位置的不同调用
- 支持递归和多次调用

#### Lock - 锁抽象
```cpp
class Lock {
    int id;
    CCPGNode* acquire;   // 加锁点
    CCPGNode* release;   // 解锁点
};
```

#### CCPGEdge - 并发关系边
```cpp
class CCPGEdge {
    enum EdgeType {
        ORDER,    // 顺序边（控制流）
        HB,       // Happens-Before 边
        CALL,     // 调用边
    };
    CCPGNode* src;
    CCPGNode* dst;
    EdgeType type;
};
```

**关键**: HB (Happens-Before) 边表示明确的先后顺序关系

### 2. 核心分析算法

#### ThreadCreationTree - 线程创建树分析

**功能**:
1. **线程枚举**: 识别所有线程及其创建关系
2. **并发关系判定**: 判断两个线程是否可能并发执行
   - `mayThreadsRunConcurrently(t1, t2)`
   - `mayHappenInParallel(t1, t2)`
3. **并发位置计算**: 对于两个并发线程，计算哪些代码位置可能并发执行
   - `computeParallelLocs(t1, t2)`
4. **线程关系分类**:
   - Sibling: 同一父线程创建的子线程
   - Descendant: 祖先-后代关系
   - Indirect Sibling: 间接兄弟关系

**关键方法**:
```cpp
bool mayThreadsRunConcurrently(Thread* t1, Thread* t2) {
    // 检查线程间的创建关系
    // 检查join点
    // 判断是否可能重叠执行
}

std::pair<LocMap, LocMap> computeParallelLocs(Thread* t1, Thread* t2) {
    // 对于t1和t2，计算可能并发执行的代码位置
    // 考虑join点的约束
    // 返回: (t1的并发位置, t2的并发位置)
}
```

#### LSAnalysis - 锁集分析

**功能**:
1. **锁识别**: 识别所有的acquire和release操作
2. **锁配对**: 将acquire和release配对成Lock对象
3. **锁集计算**: 对每个节点计算持有的锁集合
   - 过程内分析: 在函数内传播锁集
   - 过程间分析: 考虑调用关系
4. **保护性检查**: 判断两个访问是否被同一个锁保护
   ```cpp
   bool isProtectedBySameLock(NodeLoc loc1, Context ctx1, 
                              NodeLoc loc2, Context ctx2)
   ```
5. **死锁检测**: 检查锁顺序冲突
   ```cpp
   bool isDeadLock(NodeLoc loc1, Context ctx1, 
                   NodeLoc loc2, Context ctx2)
   ```

**算法思路**:
```python
def build_lockset():
    for each function:
        worklist = [entry_node]
        while worklist:
            node = worklist.pop()
            if node.type == ACQUIRE:
                node.lockset = prev.lockset + {lock}
            elif node.type == RELEASE:
                node.lockset = prev.lockset - {lock}
            else:
                node.lockset = prev.lockset
            
            for succ in node.successors:
                if succ.lockset changed:
                    worklist.add(succ)
```

### 3. 事件模型

ConCodeQL使用**基于事件的并发分析模型**：

**事件类型**:
```cpp
enum EventType {
    // 线程事件
    THREAD_CREATE,    // 线程创建
    THREAD_EXIT,      // 线程退出
    THREAD_JOIN,      // 线程汇合
    
    // 同步事件
    LOCK_ACQUIRE,     // 获取锁
    LOCK_RELEASE,     // 释放锁
    COND_WAIT,        // 条件等待
    COND_SIGNAL,      // 条件信号
    
    // 内存事件
    MEMORY_READ,      // 内存读
    MEMORY_WRITE,     // 内存写
    MEMORY_ALLOC,     // 内存分配
    MEMORY_FREE,      // 内存释放
}
```

**事件属性**:
- **Location**: 代码位置（文件:行号）
- **Context**: 调用上下文
- **Thread**: 所属线程
- **Target**: 操作的对象（锁、内存地址等）
- **LockSet**: 执行时持有的锁集
- **Order**: 线程内的执行顺序

**happens-before关系**:
```
e1 -HB-> e2 表示事件e1一定在e2之前发生

HB关系来源：
1. 程序顺序：同一线程内的顺序执行
2. 线程创建：fork -HB-> 子线程的所有事件
3. 线程汇合：子线程的所有事件 -HB-> join
4. 锁同步：unlock(m) -HB-> lock(m) (同一个锁)
5. 传递性：e1 -HB-> e2 && e2 -HB-> e3 => e1 -HB-> e3
```

---

## 🎨 ConCord 轻量级CCPG设计

### 设计原则

1. **基于事件**: 将并发分析建模为事件的偏序关系
2. **轻量化**: 去除LLVM依赖，基于语句级CPG
3. **模块化**: 清晰分离各个分析模块
4. **可扩展**: 易于添加新的分析和检测器

### 核心架构

```
┌─────────────────────────────────────────────────────────────┐
│                      CCPG Builder                            │
│  ┌────────────────────────────────────────────────────────┐ │
│  │  1. Event Extraction (事件提取)                        │ │
│  │     - 识别并发相关的语句                               │ │
│  │     - 创建Event对象                                    │ │
│  │     - 标记事件类型                                     │ │
│  └────────────────────────────────────────────────────────┘ │
│  ┌────────────────────────────────────────────────────────┐ │
│  │  2. Thread Analysis (线程分析)                         │ │
│  │     - 构建线程创建树                                   │ │
│  │     - 识别线程主函数                                   │ │
│  │     - 计算线程执行范围                                 │ │
│  └────────────────────────────────────────────────────────┘ │
│  ┌────────────────────────────────────────────────────────┐ │
│  │  3. Lockset Analysis (锁集分析)                        │ │
│  │     - 识别和配对锁操作                                 │ │
│  │     - 计算每个事件的锁集                               │ │
│  │     - 过程间传播锁集                                   │ │
│  └────────────────────────────────────────────────────────┘ │
│  ┌────────────────────────────────────────────────────────┐ │
│  │  4. Happens-Before Graph (HB图构建)                    │ │
│  │     - 程序顺序边                                       │ │
│  │     - Fork-Join边                                      │ │
│  │     - Lock-Unlock边                                    │ │
│  │     - 传递闭包计算                                     │ │
│  └────────────────────────────────────────────────────────┘ │
│  ┌────────────────────────────────────────────────────────┐ │
│  │  5. Concurrent Event Pairs (并发事件对)                │ │
│  │     - 识别可能并发的事件对                             │ │
│  │     - 过滤HB关系约束的事件                             │ │
│  │     - 缓存并发关系                                     │ │
│  └────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────┘
                            │
                            ↓
┌─────────────────────────────────────────────────────────────┐
│                   Concurrency Analyzers                      │
│  ┌──────────────────┐  ┌──────────────────┐                │
│  │  Data Race       │  │  Use-After-Free  │                │
│  │  Detector        │  │  Detector        │                │
│  └──────────────────┘  └──────────────────┘                │
│  ┌──────────────────┐  ┌──────────────────┐                │
│  │  Deadlock        │  │  Atomicity       │                │
│  │  Detector        │  │  Violation       │                │
│  └──────────────────┘  └──────────────────┘                │
└─────────────────────────────────────────────────────────────┘
```

### 数据结构设计

#### 1. Event (事件)

```python
@dataclass
class Event:
    """并发事件抽象"""
    
    # 基本信息
    id: str
    type: EventType        # 事件类型
    node: Node             # 对应的CPG节点
    location: Location     # 代码位置
    
    # 线程信息
    thread: 'Thread'       # 所属线程
    context: Context       # 调用上下文
    order: int             # 线程内的执行顺序
    
    # 同步信息
    lockset: Set[str]      # 持有的锁集合
    
    # 操作目标
    target: Optional[str]  # 操作的对象（变量名、锁名等）
    is_read: bool          # 是否为读操作
    is_write: bool         # 是否为写操作
    
    # 关系
    hb_successors: Set['Event']  # happens-before后继
    hb_predecessors: Set['Event']  # happens-before前驱


class EventType(Enum):
    """事件类型"""
    # 线程事件
    THREAD_CREATE = "thread_create"
    THREAD_EXIT = "thread_exit"
    THREAD_JOIN = "thread_join"
    
    # 同步原语
    LOCK_ACQUIRE = "lock_acquire"
    LOCK_RELEASE = "lock_release"
    COND_WAIT = "cond_wait"
    COND_SIGNAL = "cond_signal"
    
    # 内存访问
    MEMORY_READ = "memory_read"
    MEMORY_WRITE = "memory_write"
    MEMORY_ALLOC = "memory_alloc"
    MEMORY_FREE = "memory_free"
    
    # 其他
    FUNCTION_CALL = "function_call"
    FUNCTION_RETURN = "function_return"
```

#### 2. Location (位置)

```python
@dataclass
class Location:
    """代码位置"""
    file: str
    line: int
    function: str
    
    def __hash__(self):
        return hash((self.file, self.line, self.function))
    
    def __str__(self):
        return f"{self.file}:{self.line} (in {self.function})"
```

#### 3. Context (上下文)

```python
class Context:
    """调用上下文"""
    
    def __init__(self):
        self.call_stack: List[Node] = []
    
    def push(self, node: Node):
        """进入函数调用"""
        self.call_stack.append(node)
    
    def pop(self):
        """退出函数调用"""
        self.call_stack.pop()
    
    def clone(self) -> 'Context':
        """克隆上下文"""
        new_ctx = Context()
        new_ctx.call_stack = self.call_stack.copy()
        return new_ctx
    
    def __hash__(self):
        return hash(tuple(id(n) for n in self.call_stack))
    
    def __eq__(self, other):
        return self.call_stack == other.call_stack
```

#### 4. Thread (抽象线程)

```python
class Thread:
    """抽象线程"""
    
    def __init__(self, thread_id: str):
        self.id = thread_id
        self.events: List[Event] = []
        self.entry_function: Optional[Node] = None
        self.fork_event: Optional[Event] = None
        self.join_event: Optional[Event] = None
        self.parent: Optional['Thread'] = None
        self.children: Set['Thread'] = set()
        
        # 线程执行的函数集合
        self.functions: Set[Node] = set()
        
        # 按类型索引事件
        self.events_by_type: Dict[EventType, List[Event]] = defaultdict(list)
    
    def add_event(self, event: Event):
        """添加事件"""
        event.thread = self
        event.order = len(self.events)
        self.events.append(event)
        self.events_by_type[event.type].append(event)
    
    def is_main_thread(self) -> bool:
        """是否为主线程"""
        return self.parent is None
    
    def is_ancestor_of(self, other: 'Thread') -> bool:
        """是否为另一个线程的祖先"""
        current = other.parent
        while current:
            if current == self:
                return True
            current = current.parent
        return False
```

#### 5. Lock (锁)

```python
class Lock:
    """锁抽象"""
    
    def __init__(self, lock_id: str, name: str):
        self.id = lock_id
        self.name = name  # 锁变量名
        self.acquire_events: List[Event] = []
        self.release_events: List[Event] = []
    
    def add_acquire(self, event: Event):
        self.acquire_events.append(event)
    
    def add_release(self, event: Event):
        self.release_events.append(event)
```

#### 6. CCPG (并发CPG)

```python
class CCPG:
    """Concurrent Code Property Graph"""
    
    def __init__(self, cpg: CPG):
        self.cpg = cpg
        
        # 事件
        self.events: List[Event] = []
        self.events_by_id: Dict[str, Event] = {}
        self.events_by_location: Dict[Location, List[Event]] = defaultdict(list)
        
        # 线程
        self.threads: List[Thread] = []
        self.threads_by_id: Dict[str, Thread] = {}
        self.main_thread: Optional[Thread] = None
        
        # 锁
        self.locks: Dict[str, Lock] = {}
        
        # Happens-Before图
        self.hb_graph: Dict[Event, Set[Event]] = defaultdict(set)
        
        # 并发事件对缓存
        self._concurrent_pairs_cache: Optional[Set[Tuple[Event, Event]]] = None
    
    def add_event(self, event: Event):
        """添加事件"""
        self.events.append(event)
        self.events_by_id[event.id] = event
        self.events_by_location[event.location].append(event)
    
    def add_thread(self, thread: Thread):
        """添加线程"""
        self.threads.append(thread)
        self.threads_by_id[thread.id] = thread
        if thread.is_main_thread():
            self.main_thread = thread
    
    def add_hb_edge(self, from_event: Event, to_event: Event):
        """添加happens-before边"""
        self.hb_graph[from_event].add(to_event)
        from_event.hb_successors.add(to_event)
        to_event.hb_predecessors.add(from_event)
    
    def happens_before(self, e1: Event, e2: Event) -> bool:
        """判断e1是否happens-before e2"""
        # 使用传递闭包或BFS/DFS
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
    
    def may_happen_concurrently(self, e1: Event, e2: Event) -> bool:
        """判断两个事件是否可能并发"""
        # 如果有HB关系，则不可能并发
        if self.happens_before(e1, e2) or self.happens_before(e2, e1):
            return False
        
        # 如果在同一线程，不能并发
        if e1.thread == e2.thread:
            return False
        
        # 检查线程是否可能并发运行
        return self._may_threads_run_concurrently(e1.thread, e2.thread)
    
    def _may_threads_run_concurrently(self, t1: Thread, t2: Thread) -> bool:
        """判断两个线程是否可能并发运行"""
        # 如果有祖先关系
        if t1.is_ancestor_of(t2) or t2.is_ancestor_of(t1):
            # 需要检查join点
            # 简化版本：假设join会等待
            return t1.join_event is None or t2.join_event is None
        
        # 兄弟线程或无关线程，可能并发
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
```

---

## 🔨 CCPG构建算法

### Phase 1: 事件提取

```python
class EventExtractor:
    """从CPG提取并发事件"""
    
    def __init__(self, cpg: CPG):
        self.cpg = cpg
        self.event_id_counter = 0
    
    def extract_events(self) -> List[Event]:
        """提取所有事件"""
        events = []
        
        for node in self.cpg.get_all_nodes():
            event_type = self._classify_node(node)
            if event_type:
                event = self._create_event(node, event_type)
                events.append(event)
        
        return events
    
    def _classify_node(self, node: Node) -> Optional[EventType]:
        """分类节点类型"""
        signature = node.get_signature().lower()
        
        # 线程创建
        if 'pthread_create' in signature or 'std::thread' in signature:
            return EventType.THREAD_CREATE
        
        # 线程汇合
        if 'pthread_join' in signature:
            return EventType.THREAD_JOIN
        
        # 锁操作
        if 'pthread_mutex_lock' in signature or 'std::mutex::lock' in signature:
            return EventType.LOCK_ACQUIRE
        if 'pthread_mutex_unlock' in signature or 'std::mutex::unlock' in signature:
            return EventType.LOCK_RELEASE
        
        # 条件变量
        if 'pthread_cond_wait' in signature:
            return EventType.COND_WAIT
        if 'pthread_cond_signal' in signature or 'pthread_cond_broadcast' in signature:
            return EventType.COND_SIGNAL
        
        # 内存操作
        if 'free' in signature or 'delete' in signature:
            return EventType.MEMORY_FREE
        if 'malloc' in signature or 'new' in signature:
            return EventType.MEMORY_ALLOC
        
        # 变量访问（简化：检查赋值语句）
        if '=' in signature and not any(op in signature for op in ['==', '!=', '<=', '>=']):
            return EventType.MEMORY_WRITE
        
        return None
    
    def _create_event(self, node: Node, event_type: EventType) -> Event:
        """创建事件对象"""
        event_id = f"event_{self.event_id_counter}"
        self.event_id_counter += 1
        
        location = Location(
            file=node.properties.get('belongFile', ''),
            line=node.properties.get('lineno', 0),
            function=self._extract_function_name(node)
        )
        
        return Event(
            id=event_id,
            type=event_type,
            node=node,
            location=location,
            thread=None,  # 稍后分配
            context=Context(),
            order=0,
            lockset=set(),
            target=self._extract_target(node, event_type),
            is_read=event_type == EventType.MEMORY_READ,
            is_write=event_type == EventType.MEMORY_WRITE,
            hb_successors=set(),
            hb_predecessors=set()
        )
    
    def _extract_target(self, node: Node, event_type: EventType) -> Optional[str]:
        """提取操作目标"""
        signature = node.get_signature()
        
        if event_type in [EventType.LOCK_ACQUIRE, EventType.LOCK_RELEASE]:
            # 提取锁变量名
            # 简化：正则表达式提取
            import re
            match = re.search(r'\(([^)]+)\)', signature)
            if match:
                return match.group(1).strip().split(',')[0]
        
        elif event_type in [EventType.MEMORY_READ, EventType.MEMORY_WRITE]:
            # 提取变量名
            # TODO: 更复杂的解析
            pass
        
        return None
```

### Phase 2: 线程分析

```python
class ThreadAnalyzer:
    """线程分析器"""
    
    def __init__(self, cpg: CPG, events: List[Event]):
        self.cpg = cpg
        self.events = events
        self.threads: List[Thread] = []
    
    def analyze(self) -> List[Thread]:
        """分析线程"""
        # 1. 创建主线程
        main_thread = self._create_main_thread()
        self.threads.append(main_thread)
        
        # 2. 从thread_create事件识别线程
        create_events = [e for e in self.events if e.type == EventType.THREAD_CREATE]
        
        for create_event in create_events:
            child_thread = self._create_thread_from_fork(create_event, main_thread)
            self.threads.append(child_thread)
        
        # 3. 将事件分配到线程
        self._assign_events_to_threads()
        
        return self.threads
    
    def _create_main_thread(self) -> Thread:
        """创建主线程"""
        main_thread = Thread("main")
        main_entry = self._find_main_function()
        main_thread.entry_function = main_entry
        return main_thread
    
    def _create_thread_from_fork(self, fork_event: Event, parent: Thread) -> Thread:
        """从fork事件创建线程"""
        thread_id = f"thread_{len(self.threads)}"
        thread = Thread(thread_id)
        thread.parent = parent
        thread.fork_event = fork_event
        parent.children.add(thread)
        
        # 查找线程入口函数
        entry_func = self._find_thread_entry(fork_event)
        thread.entry_function = entry_func
        
        return thread
    
    def _find_thread_entry(self, fork_event: Event) -> Optional[Node]:
        """查找线程入口函数"""
        # 从fork调用的参数中提取
        # pthread_create(&tid, NULL, thread_func, arg)
        #                              ^^^^^^^^^^^
        signature = fork_event.node.get_signature()
        import re
        match = re.search(r'pthread_create\([^,]+,[^,]+,\s*([^,]+)', signature)
        if match:
            func_name = match.group(1).strip()
            # 在CPG中查找这个函数
            return self._find_function_by_name(func_name)
        return None
    
    def _assign_events_to_threads(self):
        """将事件分配到线程"""
        # 简化版本：基于控制流可达性
        for thread in self.threads:
            if thread.entry_function:
                reachable_nodes = self._get_reachable_nodes(thread.entry_function)
                for event in self.events:
                    if event.node in reachable_nodes:
                        thread.add_event(event)
```

### Phase 3: 锁集分析

```python
class LocksetAnalyzer:
    """锁集分析器"""
    
    def __init__(self, ccpg: CCPG):
        self.ccpg = ccpg
    
    def analyze(self):
        """构建锁集"""
        # 1. 识别所有锁
        self._identify_locks()
        
        # 2. 对每个线程进行过程内锁集分析
        for thread in self.ccpg.threads:
            self._analyze_thread_lockset(thread)
    
    def _identify_locks(self):
        """识别锁"""
        acquires = [e for e in self.ccpg.events if e.type == EventType.LOCK_ACQUIRE]
        releases = [e for e in self.ccpg.events if e.type == EventType.LOCK_RELEASE]
        
        # 按锁名分组
        locks_by_name = defaultdict(lambda: {'acquires': [], 'releases': []})
        
        for event in acquires:
            if event.target:
                locks_by_name[event.target]['acquires'].append(event)
        
        for event in releases:
            if event.target:
                locks_by_name[event.target]['releases'].append(event)
        
        # 创建Lock对象
        for lock_name, ops in locks_by_name.items():
            lock = Lock(f"lock_{lock_name}", lock_name)
            for e in ops['acquires']:
                lock.add_acquire(e)
            for e in ops['releases']:
                lock.add_release(e)
            self.ccpg.locks[lock_name] = lock
    
    def _analyze_thread_lockset(self, thread: Thread):
        """分析线程的锁集"""
        if not thread.entry_function:
            return
        
        # 数据流分析：传播锁集
        # lockset[node] = lockset[pred] ∪ acquired - released
        
        locksets = {}  # event -> set of locks
        worklist = []
        
        # 初始化
        if thread.events:
            locksets[thread.events[0]] = set()
            worklist.append(thread.events[0])
        
        while worklist:
            event = worklist.pop(0)
            current_lockset = locksets[event].copy()
            
            # 更新锁集
            if event.type == EventType.LOCK_ACQUIRE and event.target:
                current_lockset.add(event.target)
            elif event.type == EventType.LOCK_RELEASE and event.target:
                current_lockset.discard(event.target)
            
            event.lockset = current_lockset
            
            # 传播到后继
            # 简化：按照事件顺序
            next_idx = thread.events.index(event) + 1
            if next_idx < len(thread.events):
                next_event = thread.events[next_idx]
                old_lockset = locksets.get(next_event, set())
                new_lockset = current_lockset
                
                if new_lockset != old_lockset:
                    locksets[next_event] = new_lockset
                    if next_event not in worklist:
                        worklist.append(next_event)
```

### Phase 4: Happens-Before图构建

```python
class HappensBeforeBuilder:
    """构建Happens-Before关系"""
    
    def __init__(self, ccpg: CCPG):
        self.ccpg = ccpg
    
    def build(self):
        """构建HB图"""
        # 1. 程序顺序边（同一线程内）
        self._add_program_order_edges()
        
        # 2. Fork-Join边
        self._add_fork_join_edges()
        
        # 3. Lock同步边
        self._add_lock_synchronization_edges()
        
        # 4. 条件变量同步边
        self._add_condition_variable_edges()
    
    def _add_program_order_edges(self):
        """添加程序顺序边"""
        for thread in self.ccpg.threads:
            for i in range(len(thread.events) - 1):
                e1 = thread.events[i]
                e2 = thread.events[i + 1]
                self.ccpg.add_hb_edge(e1, e2)
    
    def _add_fork_join_edges(self):
        """添加Fork-Join边"""
        for thread in self.ccpg.threads:
            if thread.fork_event and thread.parent:
                # fork -HB-> 子线程的所有事件
                for child_event in thread.events:
                    self.ccpg.add_hb_edge(thread.fork_event, child_event)
            
            if thread.join_event and thread.parent:
                # 子线程的所有事件 -HB-> join
                for child_event in thread.events:
                    self.ccpg.add_hb_edge(child_event, thread.join_event)
    
    def _add_lock_synchronization_edges(self):
        """添加锁同步边"""
        for lock in self.ccpg.locks.values():
            # unlock -HB-> lock (同一个锁)
            # 简化：每个release -HB-> 之后的所有acquire
            for i, release_event in enumerate(lock.release_events):
                for acquire_event in lock.acquire_events:
                    # 只连接时间上可能的边
                    if self._may_follow(release_event, acquire_event):
                        self.ccpg.add_hb_edge(release_event, acquire_event)
    
    def _may_follow(self, e1: Event, e2: Event) -> bool:
        """判断e2是否可能在e1之后"""
        # 简化版本：检查是否在不同线程或者顺序正确
        if e1.thread == e2.thread:
            return e1.order < e2.order
        return True
```

---

## 🎯 下一步实施计划

### Week 1-2: 基础框架
- [x] 设计数据结构
- [ ] 实现Event类
- [ ] 实现Location和Context类
- [ ] 实现Thread类
- [ ] 实现CCPG类

### Week 3-4: 事件提取和线程分析
- [ ] 实现EventExtractor
- [ ] 实现ThreadAnalyzer
- [ ] 单元测试

### Week 5-6: 锁集和HB分析
- [ ] 实现LocksetAnalyzer
- [ ] 实现HappensBeforeBuilder
- [ ] 集成测试

### Week 7-8: 检测器实现
- [ ] 基于事件的数据竞争检测器
- [ ] 基于事件的UAF检测器

---

## 📝 总结

**核心思想**:
1. **事件抽象**: 将并发操作抽象为事件
2. **偏序关系**: 用happens-before建模执行顺序
3. **锁集分析**: 计算每个事件的同步状态
4. **并发对检测**: 找出可能并发的危险事件对

**与ConCodeQL的对比**:
- ConCodeQL: 基于LLVM IR + Phasar的精确分析
- ConCord: 基于语句级CPG的轻量化分析
- Trade-off: 牺牲部分精度，获得更好的易用性

**优势**:
- 清晰的事件模型
- 模块化的分析流程
- 易于理解和扩展
- 无需LLVM编译

