## Linux Kernel Sample Analysis Log

来源: `concurrency_cve_reports/` 抽样集（2021-2025）

### CVE-2021-47317
- 并发漏洞：否
- 结论：不纳入 query set
- 理由：powerpc BPF JIT 对 `imm` 字段判定错误，属于逻辑/解码问题，不涉及并发拓扑或同步原语。
- 参考：`concurrency_cve_reports/linux_kernel/CVE-2021-47317/summary.md`

### CVE-2021-47379
- 并发漏洞：是（UAF）
- 结论：纳入 query set
- 拓扑/同步：`blkcg->lock` 与 `q->queue_lock` 的锁覆盖；释放 `blkg->pd[plid]` 必须持 `blkcg->lock` 以与读侧互斥。
- 参考：`concurrency_cve_reports/linux_kernel/CVE-2021-47379/patch.diff`

### CVE-2021-47449
- 并发漏洞：是（锁使用不当导致 sleep in atomic / deadlock 风险）
- 结论：纳入 query set
- 拓扑/同步：`tx->lock` 为 spin_lock，修复将 `ice_clear_phy_tstamp()`（内部可能睡眠）移到锁外，避免在原子上下文持锁调用可能睡眠的路径。
- 参考：`concurrency_cve_reports/linux_kernel/CVE-2021-47449/patch_context_summary.md`

### CVE-2022-49003
- 并发漏洞：是（SRCU 读侧保护缺失导致 UAF/NULL 解引用）
- 结论：纳入 query set
- 拓扑/同步：`nvme_ns_head` siblings list 需要 `srcu_read_lock()`/`srcu_read_unlock()` 保护；删除路径需 `synchronize_srcu(&head->srcu)` 而非全局 RCU。
- 参考：`concurrency_cve_reports/linux_kernel/CVE-2022-49003/patch_context_summary.md`

### CVE-2022-49420
- 并发漏洞：是（内存可见性/竞态注解类）
- 理由：`sk->sk_bound_dev_if` 在无锁读写场景下存在并发访问，修复通过 READ_ONCE/WRITE_ONCE 保证可见性并消除数据竞争告警；属于轻量同步语义修复，而非锁/RCU 等显式同步原语。
- 参考：`concurrency_cve_reports/linux_kernel/CVE-2022-49420/summary.md`

### CVE-2022-49577
- 并发漏洞：是（内存可见性/竞态注解类）
- 理由：`sysctl_udp_l3mdev_accept` 在无锁读写下存在数据竞争，修复通过 READ_ONCE 标注读侧，保证并发可见性并避免竞态告警；属于轻量同步语义修复。
- 参考：`concurrency_cve_reports/linux_kernel/CVE-2022-49577/summary.md`

### CVE-2022-49637
- 并发漏洞：是（内存可见性/竞态注解类）
- 理由：`sysctl_fib_sync_mem` 在无锁读写下存在数据竞争，修复通过 READ_ONCE 标注读侧，避免并发读写造成的可见性问题或 KCSAN 竞争告警。
- 参考：`concurrency_cve_reports/linux_kernel/CVE-2022-49637/summary.md`

### CVE-2023-52486
- 并发漏洞：是（死锁重试路径导致重复 unref，进而 UAF）
- 理由：`drm_mode_page_flip_ioctl()` 在 deadlock 重试路径中对 fb 进行 unref 后未将指针置空，导致后续重试中可能重复 unref 同一 fb，最终释放仍在使用的对象。该问题由并发锁死处理/重试逻辑触发。
- 拓扑/同步：涉及 ww-mutex 死锁处理的 retry 流程；逻辑上是“重试边界”未重置状态，导致 refcount 失衡。
- 参考：`concurrency_cve_reports/linux_kernel/CVE-2023-52486/summary.md`

### CVE-2023-52872
- 并发漏洞：是（cleanup 与状态线更新并发导致 use-after-free/崩溃）
- 理由：`gsm_cleanup_mux()` 关闭 DLCI/停止定时器并清理资源后，仍可能有 `gsm_modem_update()` 触发状态线更新并重启定时器，访问已清理资源导致崩溃。修复通过检查 `dlci->gsm->dead` 阻断更新。
- 拓扑/同步：cleanup 生命周期与异步状态更新路径并发，缺少“cleanup 已开始”这一 barrier/guard。
- 参考：`concurrency_cve_reports/linux_kernel/CVE-2023-52872/summary.md`

### CVE-2023-53522
- 并发漏洞：是（锁顺序反转导致死锁）
- 理由：`cpu_hotplug_lock` 与 `freezer_mutex` 形成循环依赖，`freezer_apply_state()` 在 `freezer_mutex` 保护下触发 `cpus_read_lock()`（内部获取 `cpu_hotplug_lock`），导致 lockdep 报告循环锁顺序。修复通过在进入 `freezer_mutex` 前获取 `cpu_hotplug_lock`，并使用 *_cpuslocked 版本的 static_key 操作。
- 拓扑/同步：锁顺序约束（`cpu_hotplug_lock` 必须先于 `freezer_mutex`）。
- 参考：`concurrency_cve_reports/linux_kernel/CVE-2023-53522/summary.md`

### CVE-2023-53551
- 并发漏洞：是（disconnect 与 resume 并发导致空指针）
- 理由：`gserial_disconnect()` 可能先清空 `gser->ioport`，而随后唤醒中断触发 `gserial_resume()` 访问该指针导致 NULL 解引用。修复增加空指针检查并引入 `serial_port_lock` 防止检查后被并发置空。
- 拓扑/同步：生命周期 teardown 与异步 resume 并发；新增全局 `serial_port_lock` 提供互斥。
- 参考：`concurrency_cve_reports/linux_kernel/CVE-2023-53551/summary.md`

### CVE-2023-6932
- 并发漏洞：是（refcount 竞态导致 UAF）
- 理由：设备 down/退出组播时释放 `ip_mc_list`，但并发的 IGMP query 仍可能启动定时器并对已释放对象做 `refcount_inc`，触发 refcount 从 0 增加导致 UAF。修复用 `refcount_inc_not_zero()` 并在 `mod_timer()` 失败时 `ip_ma_put()` 回滚。
- 拓扑/同步：timer 启动路径与 teardown 并发；需要在启动定时器前确保对象仍存活（refcount 保护）。
- 参考：`concurrency_cve_reports/linux_kernel/CVE-2023-6932/summary.md`

### CVE-2024-27019
- 并发漏洞：是（RCU 读侧保护缺失导致 list 竞态）
- 理由：`nft_unregister_obj()` 与 `__nft_obj_type_get()` 并发时，后者遍历 `nf_tables_objects` 未使用 RCU 读锁，导致 list 竞态/潜在 UAF。修复改为 `list_for_each_entry_rcu` 并在 `nft_obj_type_get()` 侧加 `rcu_read_lock()`/`rcu_read_unlock()`。
- 拓扑/同步：RCU 读侧保护与对象生命周期回收的同步关系。
- 参考：`concurrency_cve_reports/linux_kernel/CVE-2024-27019/summary.md`

### CVE-2024-27021
- 并发漏洞：是（RTNL 相关死锁）
- 理由：`devm_led_classdev_register()` 绑定到 netdev 的资源管理在模块移除时与 RTNL 相关路径发生死锁。修复改为手动 `led_classdev_register`/`led_classdev_unregister`，避免 devm 解绑时持锁顺序冲突。
- 拓扑/同步：模块移除路径与 RTNL/LED 资源管理路径的锁顺序/生命周期冲突；通过显式 unregister 规避 devm 的自动回收。
- 参考：`concurrency_cve_reports/linux_kernel/CVE-2024-27021/summary.md`

### CVE-2024-35809
- 并发漏洞：是（runtime_idle 与 driver remove 并发导致崩溃）
- 理由：`pm_runtime_get_sync()` 不能保证已在运行的 `.runtime_idle()` 结束，导致 `.remove()` 与运行中的 idle 回调并发，触发崩溃。修复在 `pci_device_remove()` 中加入 `pm_runtime_barrier()` 等待 runtime PM 活动完成。
- 拓扑/同步：runtime PM 回调与设备移除路径的同步；通过 barrier 实现 join。
- 参考：`concurrency_cve_reports/linux_kernel/CVE-2024-35809/summary.md`

### CVE-2024-41005
- 并发漏洞：是（内存可见性/竞态注解类）
- 理由：`napi->poll_owner` 在软中断/工作线程并发访问时非原子读取，KCSAN 报告数据竞争。修复通过 `READ_ONCE` 保证读取的原子性与可见性。
- 拓扑/同步：轻量级并发读写标注，未引入锁/RCU 等重同步原语。
- 参考：`concurrency_cve_reports/linux_kernel/CVE-2024-41005/summary.md`

### CVE-2024-43869
- 并发漏洞：是（pending task work 与 event 释放并发导致泄漏/使用风险）
- 理由：perf 事件释放时未同步等待 `pending_task`，导致任务工作仍可能访问事件或阻止 refcount 正常归零，出现泄漏/潜在 UAF。修复引入 `rcuwait` 并在释放前 `perf_pending_task_sync()` 等待 pending task 完成。
- 拓扑/同步：task_work 与 event 生命周期回收之间的同步；通过 `rcuwait`/RCU grace period 实现 join。
- 参考：`concurrency_cve_reports/linux_kernel/CVE-2024-43869/summary.md`

### CVE-2024-46858
- 并发漏洞：是（锁外访问导致 UAF）
- 理由：`remove_anno_list_by_saddr()` 在释放 `entry` 后，另一路径仍在 `mptcp_pm_del_add_timer()` 访问 `entry->add_timer`，发生 UAF。修复在锁内保存 `add_timer` 指针并在锁外使用，同时将 `list_del` 移入锁内，避免锁外访问 `entry` 成员。
- 拓扑/同步：`pm.lock` 保护的 list 生命周期与 timer 停止路径并发；需要在锁内取得稳定引用并在锁外操作。
- 参考：`concurrency_cve_reports/linux_kernel/CVE-2024-46858/summary.md`

### CVE-2024-46866
- 并发漏洞：是（对象锁缺失导致 NPD/UAF）
- 理由：`bo_meminfo()` 读取 BO 状态（ttm/资源）需要持有 BO 锁，但原逻辑未锁定，状态可能并发变化导致 NPD/UAF。修复通过 `dma_resv_trylock()`/`xe_bo_lock()` 获锁，并在必要时提升引用防止 BO 被移除。
- 拓扑/同步：对象级锁（BO/resv）与列表遍历锁的配合；需要在释放 spinlock 后获取 BO 锁，再恢复列表锁。
- 参考：`concurrency_cve_reports/linux_kernel/CVE-2024-46866/summary.md`

### CVE-2024-47747
- 并发漏洞：是（timer 与 remove 并发导致 UAF）
- 理由：`ether3_ledoff` 定时器回调在设备移除后仍可能执行，访问已释放的 `dev`。修复在 `ether3_remove()` 中先 `del_timer_sync()` 取消并等待定时器回调完成。
- 拓扑/同步：timer 回调与设备移除路径并发；需要同步取消定时器（join）。
- 参考：`concurrency_cve_reports/linux_kernel/CVE-2024-47747/summary.md`

### CVE-2024-48876
- 并发漏洞：是（NMI 上下文锁获取导致死锁）
- 理由：`stack_depot_save_flags()` 在 NMI 上下文仍尝试获取 `pool_lock`，若中断时该锁已持有会死锁。修复在 NMI 中使用 `raw_spin_trylock_irqsave()`，失败则放弃，避免死锁。
- 拓扑/同步：锁与 NMI 上下文并发；NMI 需要 trylock/不可阻塞路径。
- 参考：`concurrency_cve_reports/linux_kernel/CVE-2024-48876/summary.md`

### CVE-2024-50082
- 并发漏洞：是（waitqueue 条目生命周期竞态导致崩溃）
- 理由：`rq_qos_wake_function()` 在删除 waitqueue entry 后仍访问其 `data->task`，而等待线程可能已返回并复用栈，导致 `data->task` 被覆盖并触发崩溃。修复调整顺序并使用 `list_del_init_careful()` 与 `list_empty_careful()` 配合，避免未同步的访问。
- 拓扑/同步：waitqueue 唤醒与等待线程返回路径的同步；需要保证唤醒在删除之前完成。
- 参考：`concurrency_cve_reports/linux_kernel/CVE-2024-50082/summary.md`

### CVE-2024-50138
- 并发漏洞：是（原子上下文锁类型不当导致 sleep in atomic）
- 理由：`__bpf_ringbuf_reserve()` 在关闭抢占的 tracepoint 上下文调用，使用 `spinlock_t` 在 RT 上可能睡眠，触发 “sleep in atomic”。修复改为 `raw_spinlock_t`，保证在原子上下文可用。
- 拓扑/同步：原子上下文与锁实现语义不匹配；需使用 raw spinlock 以避免调度。
- 参考：`concurrency_cve_reports/linux_kernel/CVE-2024-50138/summary.md`

### CVE-2024-50245
- 并发漏洞：是（锁子类不一致导致死锁风险）
- 理由：`mi_read` 里获取 `ni` 相关锁时使用了错误的 mutex 子类，和 `ni_lock_dir()` 的锁子类不一致，导致潜在死锁。修复改用 `ni_lock_dir()` 统一锁子类。
- 拓扑/同步：同一互斥锁的锁类/锁顺序一致性约束（lockdep 类问题）。
- 参考：`concurrency_cve_reports/linux_kernel/CVE-2024-50245/summary.md`

### CVE-2025-21970
- 并发漏洞：是（workqueue 事件与对象生命周期并发导致崩溃）
- 理由：LAG 设备从 bridge 移除后，`mlx5_bridge_wq` 仍可能反复发送 SWITCHDEV_FDB_ADD_TO_BRIDGE 事件，随后访问已销毁的 bond netdev，引发崩溃。修复调整 LAG 状态检查与 offload 条件，避免在无效状态继续触发事件。
- 拓扑/同步：workqueue 事件处理与 netdev 生命周期并发；缺少针对“上层已删除”的 guard/stop 条件。
- 参考：`concurrency_cve_reports/linux_kernel/CVE-2025-21970/summary.md`

### CVE-2025-21986
- 并发漏洞：是（递归通知导致锁重入死锁）
- 理由：switchdev 的 blocking notifier 链在处理事件时可能递归触发通知，导致同一 `rwsem` 读锁重入并触发 lockdep 警告/死锁风险。修复将 blocking notifier 替换为 raw notifier，并用 `rtnl_mutex` 保护注册/注销与事件调用。
- 拓扑/同步：通知链的递归调用与锁重入；通过 raw notifier + RTNL 统一外层同步避免读锁重入。
- 参考：`concurrency_cve_reports/linux_kernel/CVE-2025-21986/summary.md`

### CVE-2025-22014
- 并发漏洞：是（workqueue + 互斥锁导致死锁）
- 理由：`pdr_add_lookup()` 调度 locator work 后，`pdr_locator_new_server()` 同时设置完成标志并在锁内等待 domain list，响应仍在同一 ordered workqueue 上排队，导致 `pdr->list_lock` 互斥死锁和超时。修复去掉重复的 list 遍历，仅 `schedule_work()`，避免在此处持锁重入。
- 拓扑/同步：ordered workqueue 与 `pdr->list_lock` 互斥的锁顺序/重入问题；避免在回调路径重复持锁。
- 参考：`concurrency_cve_reports/linux_kernel/CVE-2025-22014/summary.md`

### CVE-2025-37897
- 并发漏洞：否（错误的锁断言导致误报）
- 理由：`plfxlc_mac_release()` 在设备探测失败或断开时调用，`mac->lock` 并不会被持有。断言本身错误，删除后行为正确，未涉及并发竞态或同步缺失。
- 拓扑/同步：无；这是错误的锁断言而非并发问题。
- 参考：`concurrency_cve_reports/linux_kernel/CVE-2025-37897/summary.md`

### CVE-2025-38643
- 并发漏洞：是（缺失 wiphy 互斥锁导致并发访问）
- 理由：`cfg80211_check_and_end_cac()` 在 worker 中调用 `wdev_chandef()`，该函数要求持有 `wiphy` mutex，但原路径未加锁，触发 lockdep 警告并存在并发访问风险。修复在函数开头加 `guard(wiphy)` / `wiphy_lock()`。
- 拓扑/同步：wiphy 互斥锁保护 `wdev`/channel state；缺少锁覆盖。
- 参考：`concurrency_cve_reports/linux_kernel/CVE-2025-38643/summary.md`
