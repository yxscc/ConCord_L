# ConCord: Motivation & Case Study
> **文档说明**: 本文档详细阐述了现有静态分析工具（以 CodeQL 为代表）在检测现代并发漏洞时的局限性，并展示 ConCord 如何通过“图 + DSL”的设计来突破这些限制。

## 1. 为什么 CodeQL 不够？ (The Limitation)

现有的静态分析工具（如 CodeQL, Infer, Joern）主要擅长处理**显式的控制流（Control Flow）**和**数据流（Data Flow）**问题。然而，现代并发漏洞（特别是 Linux 内核中的漏洞）往往源于**隐式的协议违规（Implicit Protocol Violation）**。

### 1.1 关键案例：异步任务的生命周期逃逸
**场景**：Linux 驱动程序中的 Workqueue UAF (Use-After-Free)。
**原型**：基于 **CVE-2022-50220** (USB Network Driver) 及各类 `cancel_work_sync` 缺失漏洞。

#### 问题代码示例
```c
struct my_device {
    struct work_struct work;
    int *data;
};

// [Context A] 业务逻辑或中断上下文
void event_handler(struct my_device *dev) {
    // 1. 启动异步任务（Dispatch）
    // 任务被放入全局队列，稍后在另一个线程执行 worker_func
    queue_work(system_wq, &dev->work);
}

// [Context B] 异步执行的 Worker
void worker_func(struct work_struct *w) {
    struct my_device *dev = container_of(w, struct my_device, work);
    // 2. 访问设备资源
    process_data(dev->data); 
}

// [Context C] 卸载/清理函数
void device_disconnect(struct my_device *dev) {
    // 3. 错误：直接释放资源（Retire）
    // 缺失了 barrier (如 cancel_work_sync)
    kfree(dev->data);
    kfree(dev);
}
```

#### 为什么 CodeQL 难以检测？

在 CodeQL 的视角中，程序图（CFG/DFG）是这样的：

1.  **断裂的因果链**：`queue_work` 只是一个普通的函数调用，CodeQL 默认不知道它会“启动” `worker_func`。在纯静态控制流图中，`event_handler` 和 `worker_func` 是两个孤立的图组件，没有边相连。
2.  **难以表达的“债务”语义**：
    *   CodeQL 可以写规则查 "kfree 之前是否调用了 cancel"。
    *   **但它无法回答**：“此时是否有必要调用 cancel？”
    *   如果 `queue_work` 从未发生（或者在 `if (false)` 分支里），强制要求 `cancel` 会导致大量误报（False Positives）。
    *   如果 `queue_work` 发生在另一个文件或回调中，CodeQL 的局部数据流分析无法追踪到 `dev` 对象背负了“必须等待任务结束”的债务。

**一句话总结**：
> “在 CodeQL 里你能找到 `queue_work` 和 `kfree` 在同一模块出现，但你无法表达 ‘如果 dispatch 发生，则 handler 可能在另一个线程执行并访问 dev；必须在 free 前 cancel’ 这种跨上下文、带 **Barrier Cut** 的约束。”

---

## 2. ConCord 的解决方案 (Our Approach)

我们的发现表明，这类漏洞的本质是 **"Globally Synchronized yet Protocol-Wrong"**（全局同步但协议错误）。修复它们不仅仅是加锁，而是遵守一种跨越生命周期的**协调协议（Coordination Protocol）**。

ConCord 提出了 **Graph + DSL** 的双层设计：
1.  **Graph (A-CPG)**：通过 **Spawn Edge** 显式连接异步上下文，修复断裂的控制流。
2.  **DSL (Token Semantics)**：通过 **Token（令牌/债务）** 机制，将隐式的 API 语义转化为显式的资源守恒定律。

### 2.1 我们的 DSL 设计
我们不硬编码 "UAF" 或 "Deadlock"，而是定义协议。以下是针对 Workqueue 生命周期的 DSL 定义（v2.0 语法）：

```kotlin
// 1. 定义受保护资源和“债务”令牌
resource Device bind type("struct net_device");
token AsyncJob;  // 代表一个正在飞行中(in-flight)、持有设备使用权的异步任务

// 2. 定义协调协议
protocol WorkqueueLifecycle for Device(d) {
    
    // [Source]: 发债点 (Dispatch)
    // 语义：当 queue_work 被调用时，系统产生了一个关于 d 的债务 (Token)。
    // 这意味着 d 现在被共享给了异步环境，不能随意销毁。
    action dispatch(w) matches call("queue_work", _, w) {
        produces: AsyncJob(d); 
    }

    // [Barrier]: 清偿点 (Discharge)
    // 语义：cancel_work_sync 是一个同步原语。
    // 它的执行保证了所有 pending 的任务已完成。此时债务被清偿。
    action drain(w) matches call("cancel_work_sync", w) {
        discharges: AsyncJob(d);
    }

    // [Sink]: 销毁点 (Retire)
    // 语义：kfree 是资源销毁操作。
    // 守恒定律：在销毁资源时，身上必须没有任何未清偿的债务。
    action retire(d) matches call("kfree", d) {
        requires: no AsyncJob(d);
    }
}
```

### 2.2 检测机制的可视化

当 ConCord 运行上述 DSL 时，它会在增强的程序图（Augmented CPG）上执行 **Token Liveness Analysis**：

1.  **Token 生成**：分析器在 `event_handler` 的 `queue_work` 处生成一个 `Token<AsyncJob, dev>`。
2.  **跨上下文传播**：
    *   Token 沿着 **CFG** 向下传播。
    *   Token 同时也沿着 **Spawn Edge** 传播进 `worker_func`（由此可以检测 `worker_func` 内部的逻辑，虽然此例主要关注外部销毁）。
3.  **路径探索**：
    *   分析器探索所有从 `queue_work` 到 `device_disconnect` 的可达路径。
4.  **义务检查**：
    *   如果路径经过了 `cancel_work_sync`，Token 被 **Kill**（消亡），后续路径是安全的。
    *   如果路径直接到达 `kfree`，而 Token 仍然 **Live**（存活），分析器报告 **Protocol Violation**。

### 2.3 为什么这比现有方法有效？

1.  **消除误报**：只有当 `queue_work` 和 `kfree` 之间存在实际的路径连接，且中间**确实缺失**了 `cancel` 时，才会报错。如果代码逻辑保证 `queue_work` 没执行，Token 就不会产生，也就不会报错。
2.  **原语语义注入**：
    > “没有 DSL 语义时，`cancel_work_sync` 只是一个普通 call；你需要把它解释为‘等待并禁止 handler 继续运行’（即 **Discharge** 语义）才能正确剪枝路径，否则静态分析要么漏报（认为它没用），要么误报（认为它只是普通函数）。”
3.  **非局部推理（Non-local Structure）**：通过图上的 Spawn Edge，我们把“本地的指针销毁”和“远端的异步访问”联系在了一起，这是传统基于文本或局部数据流工具无法做到的。

## 3. 总结 (Summary)

| 特性 | 现有工具 (CodeQL/Joern) | ConCord (Graph + DSL) |
| :--- | :--- | :--- |
| **视图** | 离散的函数控制流 (Inter-procedural CFG) | 包含异步时序的增强图 (Augmented CPG w/ Spawn Edges) |
| **核心逻辑** | 语法匹配 / 污点分析 (Taint Analysis) | 协议状态机 / 令牌守恒 (Token Conservation) |
| **对同步原语的理解** | 视为普通函数调用 | 视为**义务清偿者 (Obligation Discharger)** |
| **检测能力** | 只能检测显式的“数据脏流向” | 能检测隐式的“时序/生命周期协议违规” |
