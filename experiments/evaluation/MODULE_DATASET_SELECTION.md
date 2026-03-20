# Module Dataset Selection Report

Generated: 2026-03-17 (Updated: 2026-03-19)

## Overview

本文档记录了从 syzbot 并发 bug 数据集中筛选评估模块的过程和结果。目标是找到若干 Linux 内核模块-版本组合，每个组合包含 10-20 个可在同一版本上检测的 bug，以减少版本切换和图重建的开销。

## 数据来源

- **原始数据集**: `/home/ConCord/concurrency_bug_reports/syzbot/` (1807 个 bug 目录)
- **有效 bug**: 1773 个（具有完整 metadata 和 patch 信息）
- **参考脚本**: `experiments/evaluation/generate_module_dataset.py`

## 筛选流程

### 1. 按模块分组

首先将所有 bug 按其 patch 涉及的模块路径分组（取前两级目录）。

**Top 10 模块分布**:

| 排名 | 模块 | Bug 数 | 主要类型 |
|------|------|--------|----------|
| 1 | drivers/net | 187 | UAF:98, Deadlock:50, DataRace:15 |
| 2 | net/core | 179 | UAF:79, Deadlock:48, DataRace:34 |
| 3 | net/ipv4 | 173 | UAF:58, DataRace:49, Deadlock:43 |
| 4 | net/ipv6 | 148 | UAF:65, Deadlock:34, DataRace:25 |
| 5 | kernel/bpf | 87 | UAF:42, Deadlock:25, RCU:8 |
| 6 | net/netfilter | 82 | UAF:44, Deadlock:18, RCU:10 |
| 7 | arch/x86 | 78 | UAF:44, Deadlock:22, RCU:5 |
| 8 | net/sched | 67 | UAF:40, Deadlock:12, DataRace:9 |
| 9 | drivers/block | 65 | Deadlock:38, UAF:21, RCU:3 |
| 10 | drivers/usb | 63 | UAF:48, Deadlock:12 |

### 2. 版本选择策略

对于每个模块，找到一个 git commit 版本，使得该版本之后的 fix commit 数量最大化。这样可以在该版本上检测尽可能多的尚未修复的 bug。

策略：选择约 20% 位置的 fix commit 作为 pivot，这样能覆盖约 80% 的 bug。

### 3. 跨模块过滤

许多 bug 的 patch 涉及多个模块，这些 bug 无法在单一模块分析时被检测到。

**过滤规则**:
- bug 的 patch 文件中 >= 70% 的文件位于目标模块内
- 允许对应的头文件（如 `include/net/`, `include/linux/`）

### 4. Patch 质量验证

检查 patch 是否包含明确的并发问题修复（同步原语）:
- lock/mutex/spin
- rcu/srcu
- atomic/barrier
- refcount

## 最终选择

经过筛选，推荐以下 3 个模块-版本组合：

### 选定模块

| 模块 | 版本 | 日期 | Bug 数 | 类型分布 |
|------|------|------|--------|----------|
| **fs/btrfs** | 0697d9a61099^ | 2020-11-23 | 15 | Deadlock:7, UAF:6, SleepInAtomic:1, Warning:1 |
| **drivers/usb** | fc05481b2fca^ | 2019-08-05 | 25 | UAF:20, Deadlock:4, SleepInAtomic:1 |
| **sound/core** | e1a7bfe38079^ | 2018-11-24 | 27 | UAF:12, DataRace:8, Deadlock:5, SleepInAtomic:2 |

**总计**: 3 个模块, 67 个高质量 bug

> **注**: 2026-03-19 新增了 4 个小型模块，见下方"新增小型模块"章节。

### 选择理由

1. **fs/btrfs** (15 bugs)
   - 文件系统模块，自包含性好
   - Deadlock 和 UAF 类型均衡
   - 所有 bug 的 patch 都集中在 `fs/btrfs/` 目录

2. **drivers/usb** (25 bugs)
   - USB 驱动模块，经典的并发问题场景
   - 以 UAF 为主（80%），符合工具特长
   - Patch 修复清晰，包含明确的同步原语

3. **sound/core** (27 bugs)
   - 驱动类模块，类型多样性最好
   - 包含 UAF、DataRace、Deadlock 三种主要类型
   - 适合全面评估工具能力

## 新增小型模块（2026-03-19 更新）

为补充评估数据集，新增以下 4 个小型模块（均 <100K LOC），适合快速评估：

### 新增选定模块

| 模块 | LOC | 版本 | 日期 | Bug 数 | 类型分布 |
|------|----:|------|------|-------:|----------|
| **net/tipc** | 27K | 60c253069632^ | 2018-01-19 | 24 | UAF:18, RCU:3, Deadlock:1, unknown:2 |
| **net/xfrm** | 17K | 12750abad517^ | 2019-01-09 | 18 | UAF:9, RCU:5, DataRace:3, Deadlock:1 |
| **net/sctp** | 43K | 1d88ba1ebb27^ | 2018-06-05 | 18 | UAF:12, RCU:3, DataRace:2, Deadlock:1 |
| **net/l2tp** | 7K | 6b9f34239b00^ | 2018-04-11 | 14 | Deadlock:7, UAF:6, DataRace:1 |

**新增总计**: 4 个模块, 74 个高质量 bug

### 新增模块选择理由

1. **net/tipc** (27K LOC, 24 bugs) — **推荐首选**
   - 代码量适中，bug 数量最多
   - 以 UAF 为主（75%），符合工具特长
   - TIPC 协议栈自包含性好

2. **net/xfrm** (17K LOC, 18 bugs)
   - IPsec/XFRM 子系统，安全相关
   - 类型多样：UAF、RCU、DataRace 均有覆盖
   - 代码量小，运行快

3. **net/sctp** (43K LOC, 18 bugs)
   - SCTP 协议实现，网络子系统经典模块
   - UAF 占比高（67%）
   - 并发场景丰富

4. **net/l2tp** (7K LOC, 14 bugs) — **最小模块**
   - 代码量最小，适合快速验证
   - Deadlock 和 UAF 各半，类型均衡
   - L2TP 隧道协议，场景典型

## 备选模块

以下模块也通过了筛选，可作为备选：

| 模块 | LOC | 模块内 Bug | 类型 |
|------|----:|------------|------|
| net/bluetooth | 60K | 21 | UAF:18, Deadlock:1 |
| net/sched | 61K | 24 | UAF:18, Deadlock:4 |
| net/netlink | 5K | 20 | UAF:11, DataRace:7, Deadlock:2 |
| kernel/rcu | — | 48 | RCU:37, DataRace:10 |
| kernel/trace | 68K | 20 | UAF:7, Deadlock:6 |

**kernel/rcu** 虽然 bug 数多，但类型过于单一（77% 为 RCU 类型），可能不适合全面评估。

## 生成的文件

| 文件 | 用途 |
|------|------|
| `module_eval_dataset.json` | 新筛选的完整数据集（含 bug 详情） |
| `module_eval_commands.json` | 简化版评估命令配置 |
| `filtered_modules.json` | 中间过滤结果 |
| `candidate_modules.json` | 初始候选分析 |
| `final_module_selection.json` | 最终选择汇总 |

## 与现有配置的关系

现有 `module_eval_config.json` 已包含多个模块配置，用于 `run_multi_target_eval.py` 脚本。本次筛选结果可以：

1. **独立使用**: 直接使用 `module_eval_dataset.json` 进行评估
2. **合并使用**: 将新选择的模块添加到 `module_eval_config.json`

### 转换为 module_eval_config.json 格式

如需将新数据集添加到现有配置，格式如下：

```json
{
  "module": "fs/btrfs",
  "version": "0697d9a61099^",
  "version_date": "2020-11-23",
  "expected_bugs": 15,
  "bug_ids": [
    "SYZBOT-4ef9e52e464c6ff4",
    "SYZBOT-9b7c21f486f5e7f8",
    ...
  ]
}
```

## 使用说明

### 运行评估

```bash
# 切换到目标版本（以 fs/btrfs 为例）
cd /home/ConCord/targets/linux.git
git checkout 0697d9a61099^

# 使用多目标评估脚本
python experiments/evaluation/run_multi_target_eval.py --targets fs/btrfs

# 或评估所有已配置模块
python experiments/evaluation/run_multi_target_eval.py --all
```

### 效率提升

相比逐个 bug 评估：
- **版本切换**: 从 141 次减少到 7 次（原 3 + 新增 4）
- **图构建**: 从 141 次减少到 7 次
- **预计效率提升**: ~20 倍

### 运行新增小型模块

```bash
# net/tipc (推荐首选，24 bugs)
cd /home/ConCord/targets/linux.git
git checkout 60c253069632^
python experiments/evaluation/run_multi_target_eval.py --targets net/tipc

# net/l2tp (最小模块，14 bugs)
git checkout 6b9f34239b00^
python experiments/evaluation/run_multi_target_eval.py --targets net/l2tp
```

## 附录：Bug 类型说明

| 类型 | 说明 |
|------|------|
| UAF | Use-After-Free，内存释放后使用 |
| Deadlock | 死锁，锁顺序违规 |
| DataRace | 数据竞争，非原子访问共享变量 |
| RCU | RCU 使用不当 |
| SleepInAtomic | 在原子上下文中睡眠 |
| Warning | 内核警告（可能涉及并发问题） |
