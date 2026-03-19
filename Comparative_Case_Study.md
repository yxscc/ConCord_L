# ConCord: Comparative Advantage Case Study

> **文档说明**: 本文档通过一个具体的“发布协议失效 (Publication Protocol Failure)”案例，对比展示 ConCord 与“理想化”并发缺陷检测工具的能力差异。我们假设对比工具（Baseline）拥有完备的路径追踪、约束求解和数据流分析能力。

## 1. 案例选择：CVE-2024-35848 (at24 EEPROM Driver)

这个漏洞不是传统的“忘记加锁”或“数据竞争”，而是一个**安全发布 (Safe Publication)** 协议的违规。

**场景描述**：
在 `at24` 驱动的初始化（Probe）过程中，代码过早地注册了 `nvmem` 设备，然后才去测试物理连接。当测试失败时，代码回滚并释放资源。
但在“注册”和“释放”之间的微小窗口期内，该设备已经对整个系统可见，其他驱动或用户态程序可能已经获取了它的引用。当 Probe 函数释放内存时，那些已经获取引用的外部使用者就会遭遇 **Use-After-Free**。

**问题代码（简化版）**：

```c
static int at24_probe(struct i2c_client *client) {
    struct at24_data *at24;
    
    // ... 初始化 at24 结构体 ...

    // [Step 1] PUBLICATION (发布)
    // 这一行代码不仅是赋值，更是将 at24 对象挂载到了全局链表中，
    // 使其对 nvmem 子系统的其他用户可见。
    at24->nvmem = devm_nvmem_register(dev, &nvmem_config);
    if (IS_ERR(at24->nvmem)) return PTR_ERR(at24->nvmem);

    // [Step 2] TEST (测试)
    // 尝试读取一个字节来验证硬件连接
    err = at24_read(at24, 0, &test_byte, 1);
    if (err) {
        // [Step 3] ROLLBACK (回滚)
        // 失败处理：devm_nvmem_register 会在 probe 返回错误时自动释放 at24->nvmem
        // 问题在于：在 Step 1 和 Step 3 之间，已经有外部线程可能持有了引用！
        return -ENODEV;
    }

    return 0;
}
```

---

## 2. 挑战：“理想化”的 Baseline 工具为何失败？

我们假设有一个基于 **Canary** 或 **Model Checking** 的强力检测工具，它具备以下超能力：
1.  **完备的路径敏感 (Path Sensitive)**：能精确分析 `probe` 函数的所有分支。
2.  **完备的锁集/偏序分析 (Lockset/Happens-Before)**：如果看到两个线程访问同一变量，且无锁，必报 Race。
3.  **完备的约束求解 (SMT Solving)**：能解出复杂的指针别名和整数约束。

即便如此，它依然**检测不到**这个漏洞。原因如下：

### 2.1 封闭世界假设 (Closed-World Assumption)
*   **Baseline 视角**：工具分析 `at24.c`。它看到 `probe` 函数是一个单线程的执行流。
    *   执行 `register`（分配资源）。
    *   执行 `read`（失败）。
    *   执行 `return error`（触发自动资源释放）。
    *   **结论**：这是一个完美的资源管理闭环。申请了，失败了，释放了。没有内存泄漏，没有双重释放。
*   **盲区**：工具不知道 `nvmem_register` 有**副作用**——它是一个 **Publication Point**。它打破了封闭世界，引入了不可见的外部并发者（Environment Threads）。
*   除非工具硬编码了所有内核 API 的副作用（这是不可能的，有成千上万个 API），否则它只能看到显式的代码逻辑。

### 2.2 缺失的“环境模型” (Missing Environment Model)
*   **Baseline 视角**：即使工具支持多线程分析，它需要看到**谁**在竞争。
    *   这里竞争的一方是 `at24_probe`。
    *   另一方是**任意**可能的 `nvmem` 使用者（可能是另一个驱动，也可能是用户态 sysfs 读取）。
    *   这些使用者并不出现在 `at24.c` 的代码中，甚至可能不出现在编译单元中。
*   **结论**：没有显式的并发访问（Conflicting Access），就没有数据竞争（Data Race）。工具保持沉默。

---

## 3. ConCord 的优势：DSL 驱动的协议验证

ConCord 不试图去“发现”所有并发，而是允许用户（或安全专家）通过 DSL **定义**协议。我们把这个问题从“寻找未知的 Race”转化为“验证已知的 Protocol”。

### 3.1 DSL 定义：安全发布协议

我们可以定义一个名为 `SafePublication` 的协议：

```kotlin
resource Device bind type("struct at24_data");
token PubliclyVisible; // 代表对象已“泄露”给外部世界

protocol SafePublication for Device(d) {
    
    // [Action] Register
    // 语义：nvmem_register 将对象发布出去，产生 PubliclyVisible 状态。
    action publish(d) matches call("devm_nvmem_register", _, d) {
        produces: PubliclyVisible(d);
    }

    // [Action] Unregister/Failure
    // 语义：在对象被发布后，任何回滚（销毁）操作都是危险的，
    // 除非我们能证明没有外部引用（Requires No PubliclyVisible）。
    // 但在 Linux 内核中，一旦发布，通常很难撤回所有外部引用，
    // 因此这里定义为：Probe 失败路径上，不能处于 PubliclyVisible 状态。
    action probe_fail() matches return_error() {
        requires: no PubliclyVisible(d);
    }
}
```

### 3.2 ConCord 分析过程

1.  **图构建**：ConCord 解析 `at24_probe` 函数。
2.  **Token 生成**：在 `devm_nvmem_register` 调用处，生成 `PubliclyVisible` Token。
3.  **路径探索**：
    *   分析器沿着 `if (err)` 分支进入错误处理路径。
    *   到达 `return -ENODEV`。
4.  **协议检查**：
    *   DSL 规则要求：在 `probe_fail` 时，不能持有 `PubliclyVisible` Token。
    *   **现状**：Token 依然存在（因为 register 已经执行，且没有对应的 un-publish 操作能保证瞬间清除所有外部引用——事实上在并发下这是做不到的）。
    *   **报告**：**Protocol Violation**。指出“对象已发布，但在发布后发生了初始化失败并回滚，这不安全”。

### 3.3 修复方案验证

修复方案是将 `devm_nvmem_register` 移到所有初始化步骤（包括 `at24_read`）**之后**。

**ConCord 对修复后代码的分析**：
1.  执行 `at24_read`。此时尚未调用 register，没有 Token。
2.  如果 `read` 失败，返回 error。
    *   检查 `requires: no PubliclyVisible`。
    *   此时 Token 集合为空。**检查通过**。
3.  只有当 `read` 成功后，才执行 `register`（产生 Token）。
4.  函数成功返回。Token 继续存在（这是正确的，因为驱动加载成功了，对象应该对外可见）。

## 4. 总结

这个例子强有力地证明了，仅仅拥有强大的求解器和路径分析是不够的。**没有领域知识（Domain Knowledge），再强大的分析器也是盲目的。**

*   **Baseline (Canary/CodeQL)**: 看到的是 `malloc -> free` 的合法序列。
*   **ConCord**: 看到的是 `publish -> rollback` 的非法序列，因为 DSL 注入了 `publish` 的语义知识。
