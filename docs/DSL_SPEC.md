# ConCord v4 DSL Specification

本文档描述 ConCord v4 DSL (`.concord`) 的语法、语义和使用方法。

> 最新实现准则见 `docs/CURRENT_DSL.md`。本文档保留较完整的历史规格说明；
> 写新 pattern 时优先参考 current guide 中的 binding、`bracketed_by`、
> `not_between` 和 topology/pattern 分层约定。

---

## 1. DSL 三层架构

ConCord DSL 采用三层架构设计：

```
┌─────────────────────────────────────────────────────────────┐
│  Layer 3: Pattern Layer (漏洞描述层)                         │
│  - pattern: 定义漏洞检测模式                                  │
│  - event: 选择程序点                                         │
│  - check: 使用谓词描述违规条件                                │
│  - guard: 声明保护关系                                       │
└─────────────────────────────────────────────────────────────┘
                           ↓ 使用
┌─────────────────────────────────────────────────────────────┐
│  Layer 2: Topology Layer (顺序增强层)                        │
│  - Fork: 异步执行派生 (注入 SPAWN 边)                        │
│  - Join: 同步等待完成 (注入 SYNC_BARRIER 边)                 │
│  - Ordering: 偏序约束 (注入 SYNC_BARRIER 边)                 │
└─────────────────────────────────────────────────────────────┘
                           ↓ 基于
┌─────────────────────────────────────────────────────────────┐
│  Layer 1: Primitive Mapping Layer (原语映射层)               │
│  - 将并发 API 映射为拓扑原语                                  │
│  - 通过 data_flow 追踪 handler 函数                          │
│  - 例: timer_setup → Fork, del_timer_sync → Join           │
└─────────────────────────────────────────────────────────────┘
```

### 1.1 层级职责

| 层级 | 职责 | 输入 | 输出 |
|------|------|------|------|
| **原语映射** | 识别并发 API，建立 work→handler 映射 | CPG + API 模式 | WorkTable |
| **顺序增强** | 注入 SPAWN/SYNC_BARRIER 边 | WorkTable + Topology | ACPG |
| **漏洞描述** | 匹配事件，检查谓词 | ACPG + Pattern | 漏洞报告 |

---

## 2. 语法 (EBNF)

```ebnf
<spec>        ::= (<topology> | <pattern>)*

# Topology 定义
<topology>    ::= "topology" <id> "{" <primitive>+ "}"
<primitive>   ::= "primitive" <prim_kind> "{" <prim_field>+ "}"
<prim_kind>   ::= "Fork" | "Join" | "Ordering"
<prim_field>  ::= "trigger:" <selector> ";"
               |  "target:"  <selector> ";"
               |  "source:"  <selector> ";"
               |  "pre:"     <selector> ";"
               |  "post:"    <selector> ";"
               |  "data_flow:" <expr> ";"

# Pattern 定义
<pattern>     ::= "pattern" <id> "{" 
                    "use_topology:" <id> ";" 
                    <event>+ 
                    <guard>* 
                    "check" "{" <predicate_list> "}" 
                  "}"
<event>       ::= "event" <id> "matches" <selector> ("or matches" <selector>)* ";"
<guard>       ::= "guard" <id> "protects" <event_id> "when" <event_id> ("on" <expr>)? ";"
<predicate_list> ::= <predicate> (";" <predicate>)*
<predicate>   ::= ("not")? <pred_name> "(" <event_id> "," <event_id> ")"
               |  ("not")? <pred_name> "(" <event_id> "," <event_id> "," <event_id> ")"
<pred_name>   ::= "happens_before" | "happens_after" | "is_concurrent"
               |  "lexically_before" | "same_function" | "bracketed_by"
               |  "not_between"

# Selector 定义
<selector>    ::= "call" "(" <func_pat> ("," <arg_pat>)* ")"
               |  "read" "(" <expr> ")"
               |  "write" "(" <expr> ")"
               |  "access" "(" <expr> ")"
               |  "entry" "(" <expr> ")"
               |  "exit"  "(" <expr> ")"

<expr>        ::= <name> | "arg[" <int> "]" | <name> "->" <name> | <name> "." <name> | "$" <name>
<func_pat>    ::= <quoted_string>   // 支持 "*" 通配
<arg_pat>     ::= "_" | <expr>
```

---

## 3. Layer 1: 原语映射层

### 3.1 核心概念

原语映射层负责识别并发 API 并建立 **WorkTable**：

```
WorkTable: work_expression → handler_function
```

例如：
- `timer_setup(&priv->timer, my_callback, 0)` → `priv->timer → my_callback`
- `INIT_WORK(&dev->work, work_handler)` → `dev->work → work_handler`

### 3.2 支持的 API

| API | 参数 | WorkTable 映射 |
|-----|------|----------------|
| `timer_setup(timer, callback, flags)` | timer: 表达式, callback: 函数名 | timer → callback |
| `INIT_WORK(work, func)` | work: 表达式, func: 函数名 | work → func |
| `INIT_DELAYED_WORK(dwork, func)` | dwork: 表达式, func: 函数名 | dwork → func |
| `pthread_create(thread, attr, routine, arg)` | routine: 函数名, arg: 参数 | arg → routine |

### 3.3 实现机制

```python
# spawn_resolver.py 中的 scan_work_table()
for call_node in cpg.get_call_nodes():
    if is_timer_setup(call_node):
        work_expr = normalize(call_node.args[0])  # &priv->timer
        handler = normalize(call_node.args[1])     # my_callback
        work_table.add(work_expr, handler)
```

---

## 4. Layer 2: 顺序增强层 (Topology)

### 4.1 三种 Primitive

顺序增强层通过注入虚拟边来增强 CPG，形成 ACPG (Augmented CPG)。

| Primitive | 语义 | 注入边类型 | 效果 |
|-----------|------|-----------|------|
| **Fork** | 派生异步执行 | SPAWN | trigger → target (函数入口) |
| **Join** | 等待执行完成 | SYNC_BARRIER | source (函数出口) → trigger |
| **Ordering** | 偏序约束 | SYNC_BARRIER | pre → post |

### 4.2 Fork (派生)

```concord
primitive Fork {
    trigger: call("add_timer", timer);      // 触发点
    target: entry(timer->function);         // SPAWN 目标
    data_flow: timer;                       // 用于解析 handler
}
```

**语义**: 当 `add_timer(timer)` 被调用时，异步执行 `timer->function` 指向的回调函数。

**边注入**: `add_timer 节点` --SPAWN--> `callback 入口节点`

**Handler 解析**:
1. 从 `trigger` 匹配中获取 `timer` 参数值（如 `&priv->timer`）
2. 通过 `data_flow: timer` 指示使用该参数
3. 在 WorkTable 中查找 `priv->timer → callback_name`
4. 找到 `callback_name` 对应的函数入口节点

### 4.3 Join (同步)

```concord
primitive Join {
    trigger: call("del_timer_sync", timer); // 同步点
    source: exit(timer->function);          // 等待目标
}
```

**语义**: `del_timer_sync(timer)` 等待 timer 回调函数完成后才返回。

**边注入**: `callback 出口节点` --SYNC_BARRIER--> `del_timer_sync 节点`

### 4.4 Ordering (偏序)

```concord
primitive Ordering {
    pre: call("spin_lock", lock);
    post: call("spin_unlock", lock);
}
```

**语义**: `spin_lock` 必须在 `spin_unlock` 之前执行。

**边注入**: `spin_lock 节点` --SYNC_BARRIER--> `spin_unlock 节点`

### 4.5 边类型总结

```
ACPG = CPG + SPAWN edges + SYNC_BARRIER edges

边类型:
- CFG: 控制流边 (原 CPG)
- CG: 调用边 (原 CPG)
- SPAWN: 异步派生 (Fork 注入)
- SYNC_BARRIER: 同步屏障 (Join/Ordering 注入)
```

---

## 5. Layer 3: 漏洞描述层 (Pattern)

### 5.1 Event 选择器

#### 5.1.1 call(...)

```concord
event Free matches call("kfree", $obj)
              or matches call("free_netdev", $obj);
```

- 匹配指定函数的调用点
- 支持通配符: `call("queue_*", ...)`
- 支持参数绑定: `$obj` 绑定第一个参数

#### 5.1.2 entry/exit(...)

```concord
event TimerCallback matches entry($callback);
```

- `entry(func_name)`: 匹配具体函数入口
- `entry($placeholder)`: 匹配所有 **SPAWN 边目标** (如 timer callback)
- `exit(func_name)`: 匹配函数出口

#### 5.1.3 read/write/access(...)

```concord
event ReadPtr matches read($obj->ptr);
event WritePtr matches write($obj->ptr);
```

- 基于启发式匹配，**无指针分析**
- `read`: 匹配赋值语句右侧或参数
- `write`: 匹配赋值语句左侧
- `access`: 匹配任意访问

### 5.2 Check 谓词

| 谓词 | 语义 | 实现 |
|------|------|------|
| `happens_before(A, B)` | A 可达 B | ACPG 上存在 A→B 路径 |
| `happens_after(A, B)` | B 可达 A | 等价于 `happens_before(B, A)` |
| `is_concurrent(A, B)` | A, B 可能并发 | cross_spawn(A,B) ∧ ¬joined(A,B) |

#### 5.2.1 is_concurrent 详解

`is_concurrent(A, B)` 为 True 需要满足：

1. **cross_spawn(A, B)**: A 和 B 在不同执行上下文
   - 至少一个在 SPAWN 目标函数中
   - 或者通过 SPAWN 边分叉

2. **not joined(A, B)**: A 和 B 之间没有同步
   - 不存在 A→B 或 B→A 的 SYNC_BARRIER 路径

**关键点**: 即使图上存在路径（如 add_timer → callback → ...），只要跨越了 SPAWN 边且没有 JOIN 同步，仍然是并发的。

### 5.3 Guard 声明

```concord
guard LockProtect protects WriteData when AcquireLock on $lock;
```

**语义**: 声明 `WriteData` 事件应该被 `AcquireLock` 保护。

**当前实现**:
- Guard 不改变谓词判断结果
- Guard 信息输出到报告的 `constraints` 字段
- 用于下游人工验证和报告解释

**未来计划**:
- 自动检查 guard 是否满足
- 作为额外的约束条件

---

## 6. 绑定机制

### 6.1 Placeholder ($name)

```concord
event Free matches call("kfree", $obj);
event Use matches access($obj);
```

- `$obj` 在匹配时绑定到实际参数值
- 跨事件的同名 placeholder **要求绑定值相同**

### 6.2 User Binding vs Auto Binding

| 类型 | 来源 | 用于跨事件约束 |
|------|------|---------------|
| **User Binding** | 用户显式定义 ($name) | ✓ |
| **Auto Binding** | 系统自动生成 (arg[N]) | ✗ |

**示例**:
```concord
event A matches call("foo", $x);  // user_binding: {x: "ptr"}
event B matches call("bar", $y);  // user_binding: {y: "ptr"}
// 如果 x == y，事件匹配；否则不匹配
```

---

## 7. 完整示例

### 7.1 Q1: Cyclic Delayed Work Teardown UAF

**漏洞场景**: `cancel_delayed_work` 后直接 `destroy_workqueue`，未等待回调完成。

```concord
// Topology
topology LinuxKernel {
    // Delayed work 派生
    primitive Fork {
        trigger: call("queue_delayed_work", _, _, dwork);
        target: entry(dwork->work.func);
        data_flow: dwork;
    }
    
    // 同步取消
    primitive Join {
        trigger: call("cancel_delayed_work_sync", dwork);
        source: exit(dwork->work.func);
    }
    
    // 注意: cancel_delayed_work 不是 Join，它是非同步取消
}

// Pattern
pattern CyclicDelayedWorkTeardownUAF {
    use_topology: LinuxKernel;

    event NonSyncCancel matches call("cancel_delayed_work", dwork);
    event DestroyWq matches call("destroy_workqueue", wq);

    check {
        happens_before(NonSyncCancel, DestroyWq)
    }
}
```

**检测逻辑**: 如果 `cancel_delayed_work` 到 `destroy_workqueue` 存在路径，且中间没有 `cancel_delayed_work_sync`，则报告。

### 7.2 Q2: Timer vs Remove UAF

**漏洞场景**: Timer 回调与设备移除并发，未使用 `del_timer_sync` 同步。

```concord
// Topology
topology LinuxKernel {
    // Timer 派生
    primitive Fork {
        trigger: call("add_timer", timer);
        target: entry(timer->function);
        data_flow: timer;
    }
    
    primitive Fork {
        trigger: call("mod_timer", timer, _);
        target: entry(timer->function);
        data_flow: timer;
    }
    
    // Timer 同步取消
    primitive Join {
        trigger: call("del_timer_sync", timer);
        source: exit(timer->function);
    }
}

// Pattern
pattern TimerCallbackVsFree {
    use_topology: LinuxKernel;

    // Timer callback 入口 (SPAWN 目标)
    event TimerCallback matches entry($callback);
    
    // 资源释放
    event Free matches call("kfree", _)
              or matches call("free_netdev", _);

    check {
        is_concurrent(TimerCallback, Free)
    }
}
```

**检测逻辑**:
1. 通过 SPAWN 边找到 timer callback 入口
2. 检查 callback 与 Free 是否跨 SPAWN 且无 JOIN
3. 如果无 `del_timer_sync`，则 `is_concurrent` 为 True

**关键**: 使用了 `del_timer_sync` 的代码不会被报告（JOIN 同步）。

---

## 8. 配置选项

### 8.1 报告输出

- `report.json`: JSON 格式的漏洞报告
- `report.sarif`: SARIF 格式（IDE 集成）

---

## 9. 限制说明

1. **无指针分析**: 内存访问匹配是启发式的
2. **无跨文件数据流**: 当前分析范围受限于 CPG 构建
3. **Read/Write 方向是启发式的**: 基于 `=` 分割左右值
4. **Placeholder 是名称绑定**: 不是类型系统

---

## 10. 误报控制

ConCord 通过多层约束控制误报：

| 层级 | 约束 | 效果 |
|------|------|------|
| 事件匹配 | 特定函数名 | 只匹配相关 API |
| SPAWN 关系 | 需要 handler 注册 | 排除无并发代码 |
| JOIN 同步 | 识别同步机制 | 排除已同步情况 |
| 绑定约束 | 同名 placeholder | 排除无关事件组合 |

**实验结果**:
- Q1 (单文件): 1 个检测（真阳性）
- Q2 (单文件): 3 个检测（真阳性 + 相关问题）
- Q2 (6文件 3com): 0 个检测（均有正确同步）

---

## 附录: LinuxKernel Topology 常用原语

```concord
topology LinuxKernel {
    // ===== Workqueue =====
    primitive Fork {
        trigger: call("queue_work", _, work);
        target: entry(work->func);
        data_flow: work;
    }
    primitive Join {
        trigger: call("cancel_work_sync", work);
        source: exit(work->func);
    }
    
    // ===== Delayed Work =====
    primitive Fork {
        trigger: call("queue_delayed_work", _, _, dwork);
        target: entry(dwork->work.func);
        data_flow: dwork;
    }
    primitive Join {
        trigger: call("cancel_delayed_work_sync", dwork);
        source: exit(dwork->work.func);
    }
    
    // ===== Timer =====
    primitive Fork {
        trigger: call("add_timer", timer);
        target: entry(timer->function);
        data_flow: timer;
    }
    primitive Fork {
        trigger: call("mod_timer", timer, _);
        target: entry(timer->function);
        data_flow: timer;
    }
    primitive Join {
        trigger: call("del_timer_sync", timer);
        source: exit(timer->function);
    }
    
    // ===== Tasklet =====
    primitive Fork {
        trigger: call("tasklet_schedule", t);
        target: entry(t->func);
        data_flow: t;
    }
    primitive Join {
        trigger: call("tasklet_kill", t);
        source: exit(t->func);
    }
    
    // ===== RCU =====
    primitive Fork {
        trigger: call("call_rcu", head, func);
        target: entry(func);
        data_flow: head;
    }
    primitive Join {
        trigger: call("rcu_barrier");
        source: exit(*);  // 所有 RCU callback
    }
}
```
