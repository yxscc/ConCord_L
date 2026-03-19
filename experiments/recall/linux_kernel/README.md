# Linux Kernel 召回率实验（小模块并发 CVE 集）

本目录用于在 **Linux kernel 的并发类 CVE** 上做 ConCord 的召回率实验，但遵循“中型程序优先”的原则：

- **只选修复补丁改动范围很小的 CVE**（通常只涉及 1 个 `.c` 文件，路径集中）
- 数据源统一来自 `concurrency_cve_reports/linux_kernel/`（已确认修复补丁与上下文抽取）
- 每个 CVE 一个条目目录：`vulns/<VULN_ID>/{analysis.md,metadata.json}`

## 目录结构

```
linux_kernel/
├── README.md
├── sets/
│   └── query_set.md              # 本实验的查询集清单（每个 CVE 一个条目）
├── specs/
│   ├── linux_kernel_topology.concord  # Linux 内核通用拓扑定义
│   └── q1_cyclic_delayed_work_uaf.concord  # Q1: cyclic delayed work UAF
└── vulns/
    └── linux-.../
        ├── analysis.md
        └── metadata.json
```

## Specs 说明

### linux_kernel_topology.concord (项目级别通用拓扑)

定义 Linux 内核的并发原语，包括：
- **Workqueue**: `queue_work`, `cancel_work_sync`, `flush_work`
- **Delayed Work**: `queue_delayed_work`, `cancel_delayed_work_sync`, `disable_delayed_work_sync`
- **Kthread**: `kthread_create`, `kthread_run`, `kthread_stop`
- **Tasklet**: `tasklet_schedule`, `tasklet_kill`
- **Timer**: `add_timer`, `mod_timer`, `del_timer_sync`
- **RCU**: `call_rcu`, `synchronize_rcu`
- **Completion**: `complete`, `wait_for_completion`

**重要**: `cancel_delayed_work()` 和 `del_timer()` 不是有效的 Join barrier！

### q1_cyclic_delayed_work_uaf.concord

检测 cyclic delayed work 在 teardown 时的 UAF 风险：
- 对应漏洞: CVE-2025-40003
- 问题: work 回调中自我重新排队，但 teardown 用了非同步取消
- 泛化: 适用于所有 cyclic delayed work + destroy_workqueue 场景

## 选取策略（为什么仍然用 kernel）

kernel 项目整体很大，但如果把实验单元限定到“**单文件补丁** + **并发语义明确**”，分析/建模成本与中型项目相近，同时具有：

- **修复证据强**：都有明确的修复 commit / patch
- **并发原语丰富**：workqueue、RCU、refcount、spinlock/mutex、waitqueue 等
- **适合 DSL**：能够用 topology/predicate 直接表达（drain barrier、lock ordering、atomicity 等）

