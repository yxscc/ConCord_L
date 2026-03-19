## Linux Kernel 查询集（Query Set）

本查询集包含 30 个抽样 CVE（2021-2025），其中 28 个为并发漏洞，2 个为非并发漏洞。

---

## 漏洞-Query 映射总览

| Query ID | Pattern 文件 | 覆盖 CVE 数量 |
|----------|--------------|---------------|
| Q1 | q1_cyclic_delayed_work_uaf.concord | 1 |
| Q2 | q2_timer_remove_uaf.concord | 2 |
| Q3 | q3_workqueue_lifecycle_uaf.concord | 3 |
| Q4 | q4_missing_rcu_protection.concord | 1 |
| Q5 | q5_missing_srcu_protection.concord | 1 |
| Q6 | q6_lock_order_violation.concord | 5 |
| Q7 | q7_sleep_in_atomic.concord | 2 |
| Q8 | q8_nmi_context_lock.concord | 1 |
| Q9 | q9_memory_visibility.concord | 4 |
| Q10 | q10_lock_coverage_missing.concord | 4 |
| Q11 | q11_disconnect_resume_race.concord | 1 |
| Q12 | q12_runtime_pm_barrier.concord | 1 |
| Q13 | q13_waitqueue_lifecycle.concord | 1 |
| Q14 | q14_deadlock_retry_uaf.concord | 1 |
| N/A | 非并发漏洞 | 2 |

---

## 详细 CVE 列表

### Q1: Cyclic Delayed Work UAF
**Pattern**: `q1_cyclic_delayed_work_uaf.concord`

| CVE | 描述 | 漏洞类型 |
|-----|------|----------|
| CVE-2025-40003 | ocelot delayed work teardown UAF | cyclic work + destroy_workqueue |

---

### Q2: Timer vs Remove UAF
**Pattern**: `q2_timer_remove_uaf.concord`

| CVE | 描述 | 漏洞类型 |
|-----|------|----------|
| CVE-2024-47747 | ether3 driver timer vs device removal | 缺少 del_timer_sync |
| CVE-2023-6932 | IGMP timer registration on freed RCU object | refcount race |

---

### Q3: Workqueue/Task vs Lifecycle UAF
**Pattern**: `q3_workqueue_lifecycle_uaf.concord`

| CVE | 描述 | 漏洞类型 |
|-----|------|----------|
| CVE-2025-21970 | mlx5 bridge workqueue 访问已销毁 netdev | workqueue 生命周期 |
| CVE-2024-43869 | perf pending task work 与 event 释放并发 | task_work 同步 |
| CVE-2023-52872 | gsm cleanup 与 modem status 更新并发 | cleanup race |

---

### Q4: Missing RCU Read-side Protection
**Pattern**: `q4_missing_rcu_protection.concord`

| CVE | 描述 | 漏洞类型 |
|-----|------|----------|
| CVE-2024-27019 | nft_unregister_obj 与 __nft_obj_type_get 竞态 | RCU 读锁缺失 |

---

### Q5: Missing SRCU Protection
**Pattern**: `q5_missing_srcu_protection.concord`

| CVE | 描述 | 漏洞类型 |
|-----|------|----------|
| CVE-2022-49003 | nvme_ns_head siblings list SRCU 保护缺失 | SRCU 同步错误 |

---

### Q6: Lock Order Violation
**Pattern**: `q6_lock_order_violation.concord`

| CVE | 描述 | 漏洞类型 |
|-----|------|----------|
| CVE-2023-53522 | cpu_hotplug_lock 与 freezer_mutex 循环依赖 | 锁顺序反转 |
| CVE-2024-27021 | RTNL 与 LED 资源管理路径死锁 | devm 锁冲突 |
| CVE-2024-50245 | 锁子类不一致导致死锁风险 | 锁子类 |
| CVE-2025-21986 | blocking notifier 链递归导致 rwsem 重入 | 递归通知 |
| CVE-2025-22014 | ordered workqueue 与 mutex 死锁 | workqueue 锁 |

---

### Q7: Sleep in Atomic Context
**Pattern**: `q7_sleep_in_atomic.concord`

| CVE | 描述 | 漏洞类型 |
|-----|------|----------|
| CVE-2021-47449 | spinlock 持有期间调用 mutex | sleep in atomic |
| CVE-2024-50138 | 原子上下文使用 spinlock_t (RT) | 锁类型不当 |

---

### Q8: NMI Context Lock
**Pattern**: `q8_nmi_context_lock.concord`

| CVE | 描述 | 漏洞类型 |
|-----|------|----------|
| CVE-2024-48876 | stack_depot_save_flags 在 NMI 获取 pool_lock | NMI 死锁 |

---

### Q9: Memory Visibility (READ_ONCE/WRITE_ONCE)
**Pattern**: `q9_memory_visibility.concord`

| CVE | 描述 | 漏洞类型 |
|-----|------|----------|
| CVE-2022-49420 | sk->sk_bound_dev_if 无锁读写 | 数据竞争 |
| CVE-2022-49577 | sysctl_udp_l3mdev_accept 数据竞争 | 数据竞争 |
| CVE-2022-49637 | sysctl_fib_sync_mem 数据竞争 | 数据竞争 |
| CVE-2024-41005 | napi->poll_owner 数据竞争 | 数据竞争 |

---

### Q10: Lock Coverage Missing
**Pattern**: `q10_lock_coverage_missing.concord`

| CVE | 描述 | 漏洞类型 |
|-----|------|----------|
| CVE-2021-47379 | blkcg 锁覆盖不足导致 pd UAF | 锁覆盖 |
| CVE-2024-46858 | pm.lock 释放后访问 entry->add_timer | 锁外访问 |
| CVE-2024-46866 | BO 状态读取缺少对象锁 | 对象锁缺失 |
| CVE-2025-38643 | wiphy mutex 缺失导致并发访问 | mutex 缺失 |

---

### Q11: Disconnect/Resume Race
**Pattern**: `q11_disconnect_resume_race.concord`

| CVE | 描述 | 漏洞类型 |
|-----|------|----------|
| CVE-2023-53551 | gserial_disconnect 与 gserial_resume 并发 | 指针竞态 |

---

### Q12: Runtime PM Barrier
**Pattern**: `q12_runtime_pm_barrier.concord`

| CVE | 描述 | 漏洞类型 |
|-----|------|----------|
| CVE-2024-35809 | runtime_idle 与 driver remove 并发 | PM barrier 缺失 |

---

### Q13: Waitqueue Entry Lifecycle
**Pattern**: `q13_waitqueue_lifecycle.concord`

| CVE | 描述 | 漏洞类型 |
|-----|------|----------|
| CVE-2024-50082 | rq_qos_wake_function 删除 entry 后访问 | 栈生命周期 |

---

### Q14: Deadlock Retry UAF
**Pattern**: `q14_deadlock_retry_uaf.concord`

| CVE | 描述 | 漏洞类型 |
|-----|------|----------|
| CVE-2023-52486 | drm page_flip 死锁重试导致 fb 重复 unref | 重试路径 |

---

### 非并发漏洞（排除）

| CVE | 描述 | 排除原因 |
|-----|------|----------|
| CVE-2021-47317 | powerpc BPF JIT imm 字段判定错误 | 逻辑/解码问题 |
| CVE-2025-37897 | 错误的锁断言 | 非并发问题 |

---

## 统计

- **总抽样 CVE**: 30
- **并发漏洞**: 28 (93.3%)
- **非并发漏洞**: 2 (6.7%)
- **Query 数量**: 14
- **平均每 Query 覆盖**: 2.0 CVE
