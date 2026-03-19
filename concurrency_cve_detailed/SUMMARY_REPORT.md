# 并发漏洞模式总结报告 (基于 51 个 CVE 样本)

## 1. 概述

我们对 Linux Kernel 及相关组件中的 51 个并发漏洞进行了详细分析。通过对这些真实案例的解构，我们发现现代内核并发漏洞已不再局限于简单的“未加锁访问”，而是呈现出**模式化**、**语义化**的特征。

本报告将这 51 个漏洞归纳为四大类核心模式，并针对每一类模式提出了面向 ConCord DSL 的检测思路。

---

## 2. 核心模式分类

### 2.1 生命周期竞态 (Lifecycle & UAF) - 占比最高

这是最常见的一类问题，核心矛盾在于**对象销毁**与**并发访问**之间的时序错乱。

#### 2.1.1 不完全取消 (Incomplete Cancellation)
> **现象**：在释放资源前，未能完全停止相关的异步任务（Workqueue, Timer, Thread）。
> **典型案例**：
> - **CVE-2025-39945 (cnic)**: 使用 `cancel_delayed_work` (异步) 而非 `cancel_delayed_work_sync`，导致循环任务在资源释放后重跑。
> - **CVE-2025-39944 (octeontx2)**: 同上。
> - **CVE-2025-39863 (brcmfmac)**: 试图通过检查标志位 (`if (timer_on)`) 来跳过同步等待，结果标志位本身存在竞态。
> - **CVE-2025-39859 (ptp)**: 同上，`if (timer_pending)` 误导了同步决策。

#### 2.1.2 锁间隙与引用计数缺失 (Lock Gap & Refcount Missing)
> **现象**：在锁的保护范围内获取了指针，但在使用前释放了锁，且未增加引用计数。
> **典型案例**：
> - **CVE-2025-39866 (writeback)**: `Lock` -> `Get Ptr` -> `Unlock` -> `Use Ptr` -> `UAF`。
> - **CVE-2025-39877 (damon)**: 完全无锁读取共享指针。

#### 2.1.3 非原子引用计数
> **现象**：使用非原子的变量（如 `unsigned short`）管理生命周期。
> **典型案例**：
> - **CVE-2025-39826 (rose)**: `use--` 非原子操作导致 UAF。

---

### 2.2 死锁与上下文违例 (Deadlock & Context)

此类漏洞通常源于对**锁层级**或**执行上下文**（Atomic, ISR, Reclaim）的误解。

#### 2.2.1 锁倒置 (AB-BA Deadlock)
> **现象**：不同路径以相反顺序获取锁。
> **典型案例**：
> - **CVE-2025-39915 (phylink)**: 新引入的路径打破了既有的 `Lock(A) -> Lock(B)` 规则。
> - **CVE-2025-39905 (phylink)**: 为了修复竞态引入了锁，却导致了锁倒置（Chicken-and-Egg）。

#### 2.2.2 递归与重入死锁 (Recursive/Reentrancy Deadlock)
> **现象**：在持有锁的情况下执行了复杂操作（如内存分配、用户空间访问、回调），导致重入并试图再次获取同一把锁。
> **典型案例**：
> - **CVE-2025-39885 (ocfs2)**: 持有 FS 锁 -> `copy_to_user` -> Page Fault -> `page_mkwrite` -> 试图获取同一 FS 锁。
> - **CVE-2025-39843 (slub)**: 持有 Timer 锁 -> Alloc -> Wakeup Kswapd -> Timer Cancel -> 试图获取同一 Timer 锁。
> - **CVE-2025-39886 (bpf)**: 原子上下文 -> Alloc -> Memcg Hook -> Sleeping/Locking。

#### 2.2.3 上下文丢失 (Context Loss)
> **现象**：上层传递的约束标志（如 `GFP_NOFS`）在底层辅助函数中被忽略。
> **典型案例**：
> - **CVE-2025-39910 (vmalloc)**: `vmalloc` 传递了 `GFP_NOFS`，但内部 `kasan_populate` 硬编码使用 `GFP_KERNEL`，导致潜在死锁。

---

### 2.3 原子性与一致性破坏 (Atomicity & Consistency)

此类问题源于将逻辑上不可分割的操作（Transaction）拆分成了多个步骤。

#### 2.3.1 多变量更新不一致
> **现象**：指针更新了，但关联的元数据（如引用计数、状态字段）未同步更新。
> **典型案例**：
> - **CVE-2025-39927 (ceph)**: 更新 `req->r_parent` 指针时，未迁移对应的 `CEPH_CAP_PIN` 引用计数。
> - **CVE-2025-39961 (amd/iommu)**: 页表 `root` 和 `mode` 字段未原子更新，导致无锁读取者看到不一致状态。

#### 2.3.2 事务分裂 (Split Transaction)
> **现象**：为了性能过早释放锁，导致原子性被破坏。
> **典型案例**：
> - **CVE-2025-39941 (zram)**: `Lock` -> `Free` -> `Unlock` ... `Lock` -> `Set` -> `Unlock`。中间窗口允许并发干扰。

#### 2.3.3 容器/ID 竞态 (Container Race)
> **现象**：仅凭 ID 操作容器，未验证对象身份。
> **典型案例**：
> - **CVE-2025-39884 (btrfs)**: 盲目从 xarray 删除 ID，误删了并发线程刚插入的新对象（ABA问题）。
> - **CVE-2025-4598 (systemd)**: PID 复用导致的身份混淆。

---

## 3. 对 ConCord DSL 设计的启示

基于上述分析，我们需要在 ConCord 中重点构建以下 DSL 原语：

### 3.1 必须支持 "Sync Cancellation" 语义
绝大多数 UAF 都是因为没有使用 `_sync` 版本的 API。
```python
# Pattern: Async cancel followed by free
q.pattern()
 .call("cancel_delayed_work")  # Non-sync
 .call("kfree")
 .happens_before()
 .report("Async cancellation before free")
```

### 3.2 必须支持 "Lock-Context-SideEffect" 分析
死锁检测不能仅看 Lock Graph，必须结合副作用（Side Effects）。
- `Alloc(GFP_KERNEL)` implies `MaySleep` & `MayReenterFS`.
- `copy_to_user` implies `MayFault` -> `Acquire(mmap_sem)`.

### 3.3 必须支持 "Pattern-based Logic Check"
很多漏洞是逻辑模式错误，如 `if (pending) delete_sync()`。
这需要 DSL 能够匹配控制流结构（Control Dependency）。

---

## 4. 结论

通过这 51 个 CVE 的分析，我们验证了 **"基于图查询的并发缺陷检测"** 的巨大潜力。传统的基于数据流的静态分析很难捕捉到 "Incomplete Cancellation" 或 "Context Loss" 这种高层语义错误，而这正是 ConCord 的用武之地。接下来我们将着手将这些模式转化为具体的 DSL 查询规则。




