# ConCord DSL 设计文档

## 🎯 目标

为ConCord设计一个**领域特定语言 (DSL)**，用于查询和分析并发程序的CCPG。

灵感来源：
- **CodeQL**: GitHub的代码分析查询语言
- **Gremlin**: Joern使用的图遍历语言
- **Datalog**: 逻辑编程语言

但我们要设计**专门针对并发分析的DSL**。

---

## 💡 设计理念

### 1. 查询优先 (Query-First)
DSL的主要用途是**查询**，而不是命令式编程：
```
FIND events WHERE type = "mutex_lock" AND thread = "T1"
```

### 2. 并发语义内置
DSL应该理解并发概念：
```
FIND race WHERE 
    event1.is_write AND event2.is_write 
    AND event1.target = event2.target
    AND MAY_CONCURRENT(event1, event2)
    AND NOT PROTECTED_BY_SAME_LOCK(event1, event2)
```

### 3. 图遍历能力
CCPG本质是图，DSL需要支持图查询：
```
FIND paths FROM thread_create TO thread_join
```

### 4. 易读易写
```
// 好：
FIND all locks held by thread "T1"

// 不好：
SELECT l FROM locks WHERE EXISTS (e IN events WHERE e.thread.id = "T1" AND ...)
```

---

## 🎨 DSL语法设计

### 1. 基本查询结构

```
FIND <what> [FROM <source>] [WHERE <conditions>] [WITH <properties>]
```

#### 示例

```sql
-- 查询所有锁事件
FIND events WHERE type = "mutex_lock"

-- 查询特定线程的事件
FIND events FROM thread "T1"

-- 查询可能并发的写操作
FIND events WHERE is_write AND may_concurrent_with(e1, e2)
```

### 2. 实体类型

```
event           -- 并发事件
thread          -- 线程
lock            -- 锁
semaphore       -- 信号量
barrier         -- 屏障
condvar         -- 条件变量
location        -- 代码位置
```

#### 示例

```sql
-- 查询所有线程
FIND threads

-- 查询所有锁
FIND locks

-- 查询特定位置的事件
FIND events AT location "test.c:42"
```

### 3. 属性访问

```
<entity>.<property>
```

#### Event属性

```python
event.id
event.type
event.location
event.thread
event.target
event.lockset
event.is_read
event.is_write
```

#### Thread属性

```python
thread.id
thread.parent
thread.children
thread.events
thread.is_main
```

#### 示例

```sql
-- 查询主线程的所有写操作
FIND events WHERE thread.is_main AND is_write

-- 查询持有多个锁的事件
FIND events WHERE len(lockset) > 1
```

### 4. 并发关系谓词

这是DSL的核心！内置并发分析的语义：

```sql
-- Happens-Before关系
HAPPENS_BEFORE(event1, event2)
HB(e1, e2)  -- 简写

-- 可能并发
MAY_CONCURRENT(event1, event2)
CONCURRENT(e1, e2)  -- 简写

-- 锁保护
PROTECTED_BY(event, lock)
SAME_LOCK(event1, event2)

-- 线程关系
SAME_THREAD(event1, event2)
ANCESTOR_THREAD(thread1, thread2)
SIBLING_THREAD(thread1, thread2)

-- 访问关系
ACCESSES(event, variable)
CONFLICTS(event1, event2)  -- 读写冲突或写写冲突
```

#### 示例

```sql
-- 查询有HB关系的事件对
FIND (e1, e2) WHERE HAPPENS_BEFORE(e1, e2) AND e1.type = "mutex_unlock"

-- 查询可能数据竞争的事件对
FIND (e1, e2) WHERE 
    ACCESSES(e1, "shared_var") AND 
    ACCESSES(e2, "shared_var") AND
    CONFLICTS(e1, e2) AND
    MAY_CONCURRENT(e1, e2) AND
    NOT SAME_LOCK(e1, e2)
```

### 5. 图遍历

```sql
-- 基本路径查询
FIND paths FROM <start> TO <end>

-- 带条件的路径
FIND paths FROM thread_create TO thread_join 
     THROUGH mutex_lock

-- 可达性查询
REACHABLE FROM event1 VIA happens_before

-- 最短路径
SHORTEST_PATH FROM e1 TO e2
```

#### 示例

```sql
-- 查找从fork到join的所有路径
FIND paths FROM fork_events TO join_events

-- 查找线程间的同步链
FIND paths FROM thread1.events TO thread2.events
     THROUGH [mutex_unlock, mutex_lock]
```

### 6. 聚合和统计

```sql
COUNT(entities)
SUM(property)
AVG(property)
MAX(property)
MIN(property)
GROUP BY property
```

#### 示例

```sql
-- 统计每个线程的事件数
FIND threads WITH COUNT(events) AS event_count

-- 统计每个锁被获取的次数
FIND locks WITH COUNT(acquire_events) GROUP BY lock.name

-- 找出持有最多锁的事件
FIND events ORDER BY len(lockset) DESC LIMIT 10
```

### 7. 模式匹配

```sql
MATCH pattern
```

#### 示例

```sql
-- 匹配生产者-消费者模式
MATCH (
    producer: thread,
    lock_event: mutex_lock,
    signal_event: cond_signal,
    unlock_event: mutex_unlock
) WHERE
    producer.has_events(lock_event, signal_event, unlock_event) AND
    HB(lock_event, signal_event) AND
    HB(signal_event, unlock_event)

-- 匹配未配对的锁
MATCH lock_event: mutex_lock
WHERE NOT EXISTS (unlock_event: mutex_unlock 
                 WHERE SAME_LOCK(lock_event, unlock_event)
                 AND SAME_THREAD(lock_event, unlock_event))
```

---

## 📋 预定义查询模板

### 1. 数据竞争检测

```sql
-- 模板：data_race
TEMPLATE data_race():
    FIND (e1, e2) WHERE
        e1.is_write OR e2.is_write AND
        e1.target = e2.target AND
        e1.target IS NOT NULL AND
        MAY_CONCURRENT(e1, e2) AND
        NOT SAME_LOCK(e1, e2)
    RETURN (e1, e2, e1.target)

-- 使用
USE data_race()
```

### 2. 死锁检测

```sql
-- 模板：deadlock
TEMPLATE deadlock():
    FIND (t1, t2, lock1, lock2) WHERE
        t1.acquires(lock1) BEFORE t1.acquires(lock2) AND
        t2.acquires(lock2) BEFORE t2.acquires(lock1) AND
        t1 != t2
    RETURN (t1, t2, lock1, lock2)

USE deadlock()
```

### 3. Use-After-Free

```sql
-- 模板：use_after_free
TEMPLATE use_after_free():
    FIND (free_event, use_event) WHERE
        free_event.type = "memory_free" AND
        use_event.is_read OR use_event.is_write AND
        free_event.target = use_event.target AND
        HAPPENS_BEFORE(free_event, use_event)
    RETURN (free_event, use_event, free_event.target)

USE use_after_free()
```

### 4. 未配对的锁

```sql
-- 模板：unpaired_lock
TEMPLATE unpaired_lock():
    FIND lock_event WHERE
        lock_event.type IN ["mutex_lock", "rwlock_rdlock", "rwlock_wrlock"] AND
        NOT EXISTS (unlock_event WHERE
            unlock_event.type IN ["mutex_unlock", "rwlock_unlock"] AND
            SAME_LOCK(lock_event, unlock_event) AND
            SAME_THREAD(lock_event, unlock_event) AND
            HAPPENS_BEFORE(lock_event, unlock_event))
    RETURN lock_event

USE unpaired_lock()
```

---

## 🔨 查询引擎架构

```python
class ConcordQuery:
    """DSL查询引擎"""
    
    def __init__(self, ccpg: CCPG):
        self.ccpg = ccpg
        self.templates = {}  # 预定义模板
        self.context = {}    # 查询上下文
    
    def parse(self, query_string: str) -> Query:
        """解析查询字符串"""
        pass
    
    def execute(self, query: Query) -> QueryResult:
        """执行查询"""
        pass
    
    def register_template(self, name: str, template: str):
        """注册查询模板"""
        pass


class Query:
    """查询对象"""
    
    def __init__(self):
        self.operation = None  # FIND, MATCH, etc.
        self.target = None     # what to find
        self.source = None     # FROM clause
        self.conditions = []   # WHERE conditions
        self.properties = []   # WITH properties


class QueryResult:
    """查询结果"""
    
    def __init__(self, results: List[Any]):
        self.results = results
    
    def to_dict(self) -> Dict:
        """转换为字典"""
        pass
    
    def to_json(self) -> str:
        """转换为JSON"""
        pass
    
    def to_table(self) -> str:
        """转换为表格"""
        pass
```

---

## 🎯 实现计划

### Phase 1: 核心框架 (Week 1)
- [x] 定义DSL语法
- [ ] 实现简单的解析器（可以先手写，后续用ANTLR）
- [ ] 实现基本的查询执行器

### Phase 2: 基础查询 (Week 2)
- [ ] 实现FIND查询
- [ ] 实现WHERE条件
- [ ] 实现属性访问

### Phase 3: 并发谓词 (Week 3)
- [ ] 实现HAPPENS_BEFORE
- [ ] 实现MAY_CONCURRENT
- [ ] 实现SAME_LOCK等

### Phase 4: 高级特性 (Week 4)
- [ ] 图遍历查询
- [ ] 模式匹配
- [ ] 查询模板

---

## 📝 简单查询示例

### 示例1: 查找所有线程

```python
from concord.dsl import ConcordQuery

query_engine = ConcordQuery(ccpg)

# 方式1：DSL字符串
results = query_engine.execute("FIND threads")

# 方式2：Python API
results = query_engine.find_threads()

print(f"Found {len(results)} threads")
for thread in results:
    print(f"  - {thread}")
```

### 示例2: 查找数据竞争

```python
# 使用预定义模板
results = query_engine.use_template("data_race")

for e1, e2, var in results:
    print(f"Data race on {var}:")
    print(f"  {e1.location}")
    print(f"  {e2.location}")
```

### 示例3: 自定义查询

```python
query = """
FIND (lock_event, unlock_event) WHERE
    lock_event.type = "mutex_lock" AND
    unlock_event.type = "mutex_unlock" AND
    SAME_LOCK(lock_event, unlock_event) AND
    SAME_THREAD(lock_event, unlock_event)
GROUP BY lock_event.target
"""

results = query_engine.execute(query)
```

---

## 🌟 DSL的优势

### 1. 声明式 vs 命令式

```python
# 命令式（传统方式）
races = []
for e1 in ccpg.events:
    for e2 in ccpg.events:
        if e1.is_write and e2.is_write:
            if e1.target == e2.target:
                if ccpg.may_happen_concurrently(e1, e2):
                    if not ccpg.protected_by_same_lock(e1, e2):
                        races.append((e1, e2))

# 声明式（DSL）
races = query_engine.execute("""
    FIND (e1, e2) WHERE
        e1.is_write AND e2.is_write AND
        e1.target = e2.target AND
        MAY_CONCURRENT(e1, e2) AND
        NOT SAME_LOCK(e1, e2)
""")
```

### 2. 可复用的模板

```python
# 定义一次，到处使用
query_engine.register_template("data_race", """
    FIND (e1, e2) WHERE ...
""")

# 在不同项目中使用
results1 = query_engine.use_template("data_race")  # 项目A
results2 = query_engine.use_template("data_race")  # 项目B
```

### 3. 易于扩展

```python
# 用户可以定义自己的查询
custom_query = """
    FIND events WHERE
        type = "mutex_lock" AND
        thread.id STARTS_WITH "worker_" AND
        len(lockset) > 2
"""
```

---

## 🎉 总结

ConCord DSL的特点：
- ✅ **并发语义内置** - HAPPENS_BEFORE, MAY_CONCURRENT等
- ✅ **图遍历能力** - 支持路径查询和可达性分析
- ✅ **易读易写** - 类SQL语法，易于学习
- ✅ **可扩展** - 支持自定义查询和模板
- ✅ **多种输出** - JSON, 表格, 图形等

下一步就是实现这个DSL查询引擎！

