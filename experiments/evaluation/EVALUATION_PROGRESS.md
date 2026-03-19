# ConCord Evaluation Progress

Last updated: 2026-03-19
Owner: ConCord evaluation workflow

## 1) 这是什么工具

ConCord 是一个基于 CPG/ACPG + DSL 规则的并发缺陷检测工具，主要覆盖：

- Deadlock（锁顺序/上下文冲突）
- UAF（异步释放与访问时序问题）
- 部分 DataRace/RCU 相关模式

检测入口为 `concord/main.py`，规则位于 `experiments/recall/linux_kernel/specs/*.concord`。

## 2) 实验资产位置

- 数据集配置：`experiments/evaluation/module_eval_config.json`
- 多目标评估脚本：`experiments/evaluation/run_multi_target_eval.py`
- 单模块评估脚本：`experiments/evaluation/run_module_eval.py`
- 结果目录：`experiments/evaluation/results/`
- DSL 规则目录：`experiments/recall/linux_kernel/specs/`
- syzbot 原始语料：`concurrency_bug_reports/syzbot/`

## 3) 如何做实验

### 3.1 常用命令

```bash
# 列出可用模块
python3 experiments/evaluation/run_multi_target_eval.py --list

# 评估指定模块
python3 experiments/evaluation/run_multi_target_eval.py --targets net/core drivers/net_root fs/btrfs

# 单模块（旧流程）
python3 experiments/evaluation/run_module_eval.py --module "net/core"
```

### 3.2 配置方式

在 `module_eval_config.json` 中配置：

- `module`：逻辑模块名
- `target_path`：实际分析目录（可选）
- `version`：目标 commit
- `bug_ids`：该数据集的基准 bug 列表
- `root_files_only`：是否只分析根目录文件（如 `drivers/net_root`）

## 4) 之前做过的关键尝试（简述）

- 数据集清洗：剔除了非并发问题、跨模块不可评估样本、以及“目标 commit 尚未引入”的 bug。
- 规则增强：新增/修正多组 lock/UAF/RCU 规则（含 `q18~q23` 相关模式）。
- 谓词增强：新增 `bracketed_by` 三元谓词，降低 RCU 锁配对类误报。
- 性能优化：
  - 日志降噪（按 pattern 摘要输出）
  - 锁序相关引入 LDG 快剪枝
  - 本轮新增 `is_concurrent` 快剪枝（见第 6 节）

## 5) 当前核心检测结果

### 5.1 已完成数据集

| 数据集 | 规模 | 基准 Bug | 结果 |
|---|---:|---:|---|
| `net/core` | ~82K LOC | 16 | 12/16（75.0%） |
| `drivers/net_root` | ~44K LOC | 8 | 5/8（62.5%） |

> 两个已完成数据集合计：17/24（70.8%）。

### 5.2 `fs/btrfs`（关键状态）

- 基准：7 个 bug（3 Deadlock + 4 UAF）
- 曾经的“全量 spec”运行在 DSL 阶段**卡住/中断**于：
  - `Pattern 10/109: RCUListTraversalRace`
  - 当时 `pairs=12064`
- 为避免该瓶颈，改为“定向 spec”运行（仅 Deadlock/UAF 相关规则），并与 `is_concurrent` 优化并行验证。

## 6) 本轮重点：is_concurrent 优化（已落地）

代码位置：

- `concord/acpg/predicate_engine.py`
- `concord/acpg/v4_checker.py`

已实现内容：

1. **同函数快速拒绝**
   - `may_concurrent(a,b)` 中若 `a_fn == b_fn`，直接 `False`。
2. **双非-SPAWN函数快速拒绝**
   - 两侧函数都不在 `spawn_targets` 时直接 `False`。
3. **函数级预计算**
   - 预计算函数级 `CG/SPAWN` 可达关系（`_func_spawn_reachable`）。
4. **checker 侧批量预筛**
   - 对 `is_concurrent/may_concurrent` 的 pair 先按函数分组过滤，减少无效 BFS。

验证状态：

- 语法检查通过（`py_compile`）。
- 合成 smoke test 通过。
- 已在真实评估流程中使用。

## 7) 当前运行中的实验

- `fs/btrfs` 定向评估脚本：`experiments/evaluation/run_btrfs_targeted.py`
- 仅加载 6 个 spec（topology + deadlock/UAF 相关）
- 日志路径示例：`experiments/evaluation/results/btrfs_targeted_20260319_094140/output.log`
- 当前状态：C2Graph/CPG 已完成，DSL 已推进至中段 pattern（长耗时主要在 timer/workqueue 族）。

## 8) 结论与下一步

- ConCord 在 `net/core` 与 `drivers/net_root` 上已获得可复现的基础 recall（75.0% / 62.5%）。
- `fs/btrfs` 的主要性能阻塞点已明确：`RCUListTraversalRace`（全量规则下）。
- 已通过“定向规则 + `is_concurrent` 快剪枝”推进可执行实验路径。

下一步：

1. 完成 `fs/btrfs` 定向 run，统计 7-bug 集合的 recall。
2. 对比优化前后 `is_concurrent` 密集 pattern 的耗时差异。
3. 视结果决定是否加入 pattern 级超时/预算控制（仅性能保护，不改语义）。

