# ConCord Evaluation Progress

Last updated: 2026-03-19 22:55

## 1) 工具简介

ConCord 是基于 CPG/ACPG + DSL 规则的并发缺陷检测工具，覆盖 Deadlock、UAF、DataRace/RCU 等模式。

- 检测入口：`concord/main.py`
- DSL 规则：`experiments/recall/linux_kernel/specs/*.concord`
- 评估脚本：`experiments/evaluation/run_multi_target_eval.py`

## 2) 历史评估结果

| 数据集 | LOC | Bug 数 | Recall |
|--------|----:|-------:|--------|
| `net/core` | 82K | 16 | 12/16 (75.0%) |
| `drivers/net_root` | 44K | 8 | 5/8 (62.5%) |

合计：**17/24 (70.8%)**

## 3) 本轮实验 (2026-03-19)

### 3.1 数据集

本轮评估使用 6 个小型模块（均 <100K LOC），来自 `MODULE_DATASET_SELECTION.md`：

| 模块 | 版本 | LOC | Bug 数 | 类型分布 |
|------|------|----:|-------:|----------|
| `sound/core` | `e1a7bfe38079^` | 45K | 27 | UAF:12, DataRace:8, Deadlock:5 |
| `drivers/usb/misc` | `fc05481b2fca^` | 24K | 8 | UAF:8 |
| `net/tipc` | `60c253069632^` | 27K | 24 | UAF:18, RCU:3, Deadlock:1 |
| `net/xfrm` | `12750abad517^` | 17K | 18 | UAF:9, RCU:5, DataRace:3 |
| `net/sctp` | `1d88ba1ebb27^` | 43K | 18 | UAF:12, RCU:3, DataRace:2 |
| `net/l2tp` | `6b9f34239b00^` | 7K | 14 | Deadlock:7, UAF:6 |

**总计**：163K LOC，109 bugs

### 3.2 检测结果

运行命令：
```bash
python3 experiments/evaluation/run_multi_target_eval.py \
    --targets sound/core drivers/usb/misc net/tipc net/xfrm net/sctp net/l2tp
```

结果目录：`experiments/evaluation/results/multi_eval_20260319_215639/`

| 模块 | 预期 Bugs | Findings | 耗时 |
|------|----------:|---------:|-----:|
| `sound/core` | 27 | 22 | 240s |
| `drivers/usb/misc` | 8 | 20 | 144s |
| `net/tipc` | 24 | 223 | 240s |
| `net/xfrm` | 18 | 18 | 89s |
| `net/sctp` | 18 | 20 | 182s |
| `net/l2tp` | 14 | 0 | 48s |

**总计**：109 bugs，303 findings，**15.7 分钟**完成

### 3.3 LLM Recall 分析

使用 `llm_recall_analyzer.py` 对 findings 与 ground truth bugs 进行匹配：

```bash
python3 experiments/evaluation/llm_recall_analyzer.py \
    --results-dir experiments/evaluation/results/multi_eval_20260319_215639 \
    --output experiments/evaluation/results/multi_eval_20260319_215639/llm_recall_analysis.json
```

**结果**：
- 数据集 Bug 总数：101（部分 bug 无法加载）
- 匹配到的 Bug：**1**
- **Recall：1.0%**

**匹配到的 Bug**：
- `SYZBOT-48df349490c36f9f`: KASAN: use-after-free Read in snd_info_free_entry
- 被 4 个 findings (ID 15-18) 匹配，confidence: medium

### 3.4 低 Recall 原因分析

LLM 分析显示主要未匹配原因为 `location_mismatch`：

1. **代码位置不匹配**：我们的 findings 检测到的代码位置与实际 bug 修复位置不同
   - 例如：多个 bug 在 `sound/core/timer.c`，但 findings 在 `sound/core/seq/*`、`sound/core/pcm*` 等

2. **Pattern 覆盖不足**：部分 bug 类型没有对应的 pattern
   - 例如：`InsufficientLockScope`（锁范围不足）、`RaceAddRemoveControl`（添加/删除竞争）

3. **数据集质量问题**：
   - 部分 bug 的 fix commit 涉及多个文件，难以精确定位
   - 部分 bug 的触发位置与修复位置不同

4. **跨模块 bug**：部分 bug 的 patch 涉及多个模块，单模块分析无法覆盖

## 4) 本轮优化

### 4.1 DSL `bracketed_by` 谓词优化

**问题**：使用两个 `happens_before` 表达"操作在锁内"的语义时，pairs 数量爆炸。

例如 `SpinlockHoldSleepingAlloc` pattern 在 `fs/btrfs` 上有 62832 pairs，导致检测卡住超过 2 小时。

**方案**：将 `happens_before(Lock, Action) + happens_before(Action, Unlock)` 改为 `bracketed_by(Action, Lock, Unlock)`。

`bracketed_by` 谓词利用 `$lock` 变量约束，只检查同一把锁的 lock/unlock 配对。

**已修改的 pattern**：

| 文件 | Pattern | 修改前 | 修改后 |
|------|---------|--------|--------|
| `q7_sleep_in_atomic.concord` | `SpinlockHoldSleepingAlloc` | 2x happens_before | bracketed_by |
| `q7_sleep_in_atomic.concord` | `AtomicContextSpinlock` | 2x happens_before | bracketed_by |
| `q7_sleep_in_atomic.concord` | `SpinlockIndirectSleep` | 2x happens_before | bracketed_by |
| `q21_object_lifecycle_uaf.concord` | `LockContainerFreeBeforeUnlock` | 2x happens_before | bracketed_by |
| `q21_object_lifecycle_uaf.concord` | `DevlinkReporterLockUAF` | 2x happens_before | bracketed_by |
| `q19_netdev_unregister_lookup_uaf.concord` | `LockUnlockAfterDestroy` | 2x happens_before | bracketed_by |
| `q19_netdev_unregister_lookup_uaf.concord` | `DevlinkReporterDestroyUnlock` | 2x happens_before | bracketed_by |
| `q10_lock_coverage_missing.concord` | `LockReferenceEscape` | 部分改为 bracketed_by |

**效果**：
- 优化前：`SpinlockHoldSleepingAlloc` 在 btrfs 上卡住 2+ 小时
- 优化后：同类 pattern 在 sound/core 上 < 1 秒完成

### 4.2 新增小型数据集

在 `MODULE_DATASET_SELECTION.md` 和 `module_eval_config.json` 中新增 4 个小型模块：

| 模块 | LOC | Bug 数 | 推荐版本 |
|------|----:|-------:|----------|
| `net/tipc` | 27K | 24 | `60c253069632^` |
| `net/xfrm` | 17K | 18 | `12750abad517^` |
| `net/sctp` | 43K | 18 | `1d88ba1ebb27^` |
| `net/l2tp` | 7K | 14 | `6b9f34239b00^` |

## 5) 问题与下一步

### 5.1 当前问题

1. **Recall 过低 (1%)**：检测到的 findings 与 ground truth bugs 位置不匹配
2. **Pattern 覆盖不足**：需要针对具体 bug 类型设计更精确的 pattern
3. **数据集选择**：syzbot 数据集的 bug 可能过于复杂，难以用通用 pattern 覆盖

### 5.2 可能的改进方向

1. **精确化 Pattern**：
   - 分析 miss 的 bug，提取共性，设计新 pattern
   - 参考 LLM 建议的 `suggested_pattern` 字段

2. **扩展事件匹配**：
   - 增加更多函数签名匹配
   - 支持更细粒度的代码位置约束

3. **数据集优化**：
   - 筛选更"典型"的并发 bug（修复位置集中、pattern 明确）
   - 考虑使用 CVE 数据集替代 syzbot

4. **评估方法改进**：
   - 除了精确匹配，考虑"相关性"评估（同文件、同函数）
   - 引入 precision 指标，评估 findings 质量

### 5.3 待完成任务

- [ ] 分析 `net/l2tp` 为何 0 findings（14 bugs 全部 miss）
- [ ] 针对高频 miss 原因设计新 pattern
- [ ] 评估 `fs/btrfs_v2` (139K LOC) - 之前因超时终止

