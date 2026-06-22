# ConCord 并发缺陷检测实验设计与报告模板

## 1. 研究目标与假设

### 1.1 研究问题

- RQ1: 在模块级 Linux 内核并发缺陷检测任务上，ConCord 的 recall / precision 相对基线工具表现如何？
- RQ2: 通过 pattern 收紧（降低过宽匹配）后，能否在不显著降低 recall 的前提下显著降低误报？
- RQ3: 在数据竞争（DataRace）类缺陷上，是否可以通过更强约束的 pattern 获得可接受的 precision？

### 1.2 核心假设

- H1: 结构化 pattern + 拓扑约束（Fork/Join/Ordering）相比纯语法匹配能够降低误报。
- H2: 对高 FP pattern 做 targeted tightening 后，findings 总量显著下降，而 recall 变化有限。
- H3: DataRace 相关 pattern 若增加对象一致性/同步语义约束，可避免“召回提升但误报爆炸”。

---

## 2. 数据集与划分策略

> 目标：避免“用同一批样本提取 pattern 再评估”的数据泄漏。

### 2.1 原始数据来源

- 数据集：`/home/ConCord/concurrency_bug_reports/syzbot/`
- 辅助文档：`experiments/evaluation/MODULE_DATASET_SELECTION.md`
- 模块配置：`experiments/evaluation/module_eval_config.json`

### 2.2 划分原则（强制解耦）

- **Pattern 提取集（Dev/Extraction Set）**：
  - 用于归纳并迭代 DSL pattern。
  - 仅允许用于“模式发现/规则调参”，不得作为主结果报告集。
- **评估集（Held-out Evaluation Set）**：
  - 模块与版本与提取集解耦（建议模块级 disjoint）。
  - 仅用于最终主结果统计。

### 2.3 本轮评估集（8 模块，已配置）

| 模块 | 版本 | 日期 | expected_bugs | excluded_ext_fix | excluded_not_concurrency | eligible_gt |
|------|------|------|--------------:|-----------------:|-------------------------:|------------:|
| `net/core` | `e6a41c23df0d` | 2020-02-16 | 16 | 0 | 0 | 16 |
| `drivers/net_root` | `8a2094d679d9` | 2022-01-10 | 8 | 0 | 0 | 8 |
| `sound/core` | `e1a7bfe38079^` | 2018-11-24 | 27 | 2 | 2 | 23 |
| `drivers/usb/misc` | `fc05481b2fca^` | 2019-08-05 | 12 | 1 | 1 | 10 |
| `net/tipc` | `60c253069632^` | 2018-01-19 | 24 | 17 | 2 | 5 |
| `net/xfrm` | `12750abad517^` | 2019-01-09 | 18 | 8 | 7 | 3 |
| `net/sctp` | `1d88ba1ebb27^` | 2018-06-05 | 18 | 17 | 0 | 1 |
| `net/l2tp` | `6b9f34239b00^` | 2018-04-11 | 14 | 13 | 0 | 1 |

> 注：`eligible_gt = expected_bugs - excluded_ext_fix - excluded_not_concurrency`。  
> `excluded_*` 定义见 `module_eval_config.json` 的 `excluded_bugs` 字段。

### 2.4 Pattern 提取集（建议填写，要求与评估集解耦）

| 模块 | 版本 | 用途 | 备注 |
|------|------|------|------|
| `TBD` | `TBD` | pattern discovery | 与评估集模块 disjoint |
| `TBD` | `TBD` | counterexample collection | 覆盖 UAF/Deadlock/DataRace |
| `TBD` | `TBD` | ablation tuning | 仅用于规则调参 |

---

## 3. Pattern 提取与收敛流程

### 3.1 流程概述

1. 从提取集收集 `TP / FP / FN` 证据样本（按 pattern 分桶）。
2. 对每个 pattern 做“局部修改”：
   - 收紧 event selector（减少泛匹配）
   - 增加 guard（同步屏障/生命周期语义）
   - 增加约束（`contains` / `same_obj` / `spawn_kind_is`）
3. 在提取集做快速回归，检查：
   - findings 是否显著下降
   - recall 是否保持
4. 冻结 pattern 版本（tag），在评估集运行一次完整评估。

### 3.2 本轮关键优化（已执行）

- `DisconnectVsIOOperationRace`：收紧 `IOStart` 与 `DeviceFree` 的宽泛匹配。
- `TimerCallbackVsFree`：引入 `spawn_kind_is($callback, "timer")`，区分 timer/workqueue。
- `CallRcuThenKfree`：增加 `contains($obj, $head)`。
- `LockContainerFreeBeforeUnlock`：移除过于通用的 `kfree/kvfree/vfree`。

### 3.3 变更记录表（模板）

| Pattern | 变更类型 | 变更前问题 | 变更后约束 | 预期影响 |
|--------|---------|-----------|-----------|---------|
| `DisconnectVsIOOperationRace` | selector tightening | IOStart 过宽 | USB-IO + 具体函数 | FP 显著下降 |
| `TimerCallbackVsFree` | semantic constraint | timer/workqueue 混淆 | `spawn_kind_is(..., "timer")` | 保 recall 降 FP |
| `CallRcuThenKfree` | object relation | kfree 关联弱 | `contains($obj, $head)` | 降低误匹配 |
| `LockContainerFreeBeforeUnlock` | selector pruning | 通用 free 过多 | 仅保留语义强销毁 | 降低噪声 |

---

## 4. 实验设置与复现

### 4.1 运行命令

```bash
python3 experiments/evaluation/run_multi_target_eval.py \
    --targets net/core drivers/net_root sound/core drivers/usb/misc net/tipc net/xfrm net/sctp net/l2tp \
    --output eval_precision_opt_20260322
```

```bash
python3 experiments/evaluation/llm_recall_analyzer.py \
    --results-dir experiments/evaluation/results/eval_precision_opt_20260322 \
    --output experiments/evaluation/results/eval_precision_opt_20260322/llm_recall_analysis.json
```

### 4.2 度量定义

- `Findings`: 工具输出告警数（去重后）。
- `Eligible GT`: 参与评估的 ground truth bug 数。
- `Recall`: `matched_bugs / eligible_gt`。
- `Precision (finding-level)`: `TP_findings / total_findings`。
- `Pattern efficiency`: 每个 pattern 的 `findings`, `recalled_bugs`, `TP/FP` 结构。

### 4.3 统计建议

- 对 recall 使用 Wilson 区间或 bootstrap 置信区间。
- 对 findings 下降比例给出相对变化（%）和绝对变化（Δ）。
- 对 pattern 级别结果报告 Top-K FP 贡献。

### 4.4 运行指令与日志位置（可后台执行）

#### A) 完整评估（8 模块）

```bash
python3 experiments/evaluation/run_multi_target_eval.py \
    --targets net/core drivers/net_root sound/core drivers/usb/misc net/tipc net/xfrm net/sctp net/l2tp \
    --output eval_precision_opt_20260322
```

- 结果目录：`experiments/evaluation/results/eval_precision_opt_20260322/`
- 汇总文件：`experiments/evaluation/results/eval_precision_opt_20260322/summary.json`
- 本次运行日志：`/root/.cursor/projects/home-ConCord/terminals/264846.txt`

#### B) LLM recall 分析（建议夜间后台）

```bash
python3 experiments/evaluation/llm_recall_analyzer.py \
    --results-dir experiments/evaluation/results/eval_precision_opt_20260322 \
    --output experiments/evaluation/results/eval_precision_opt_20260322/llm_recall_analysis.json
```

- 输出文件：`experiments/evaluation/results/eval_precision_opt_20260322/llm_recall_analysis.json`
- 本次后台运行日志：`/root/.cursor/projects/home-ConCord/terminals/231002.txt`

#### C) 快速查看后台状态

```bash
# 1) 查看终端日志尾部（是否有 exit_code）
read /root/.cursor/projects/home-ConCord/terminals/231002.txt

# 2) 查看 recall 文件是否已生成
ls -la experiments/evaluation/results/eval_precision_opt_20260322/llm_recall_analysis.json
```

---

## 5. 结果总表（预留两款对比工具）

> 说明：Tool-A / Tool-B 为预留对比位，可替换为你实际使用的基线工具名。

### 5.1 Overall 指标

| 方法 | Total Findings | Eligible GT | Recalled Bugs | Recall | TP Findings | Precision (finding-level) | 备注 |
|------|---------------:|------------:|--------------:|-------:|------------:|--------------------------:|------|
| ConCord (pre-tightening) |  |  |  |  |  |  | |
| ConCord (post-tightening) |  |  |  |  |  |  | |
| Tool-A |  |  |  |  |  |  | |
| Tool-B |  |  |  |  |  |  | |

### 5.2 模块级结果

| Module | Eligible GT | ConCord Findings | ConCord Recall | Tool-A Findings | Tool-A Recall | Tool-B Findings | Tool-B Recall |
|--------|------------:|-----------------:|---------------:|----------------:|--------------:|----------------:|--------------:|
| `net/core` |  |  |  |  |  |  |  |
| `drivers/net_root` |  |  |  |  |  |  |  |
| `sound/core` |  |  |  |  |  |  |  |
| `drivers/usb/misc` |  |  |  |  |  |  |  |
| `net/tipc` |  |  |  |  |  |  |  |
| `net/xfrm` |  |  |  |  |  |  |  |
| `net/sctp` |  |  |  |  |  |  |  |
| `net/l2tp` |  |  |  |  |  |  |  |
| **Total** |  |  |  |  |  |  |  |

### 5.3 Pattern 级分析（ConCord）

| Pattern | Findings (pre) | Findings (post) | ΔFindings | Recalled Bugs (pre) | Recalled Bugs (post) | 风险评估（Recall 损失） |
|--------|---------------:|----------------:|----------:|--------------------:|---------------------:|-------------------------|
| `DisconnectVsIOOperationRace` |  |  |  |  |  | |
| `TimerCallbackVsFree` |  |  |  |  |  | |
| `CallRcuThenKfree` |  |  |  |  |  | |
| `LockContainerFreeBeforeUnlock` |  |  |  |  |  | |
| 其他 |  |  |  |  |  | |

---

## 6. 案例分析（Case Studies）

### 6.1 TP 案例（建议 2-3 个）

#### Case-TP-1: `TBD`
- Bug ID:
- 模块/版本:
- Pattern:
- 关键时序证据:
- 为什么是 TP:
- 与 Tool-A/Tool-B 对比:

#### Case-TP-2: `TBD`
- Bug ID:
- 模块/版本:
- Pattern:
- 关键时序证据:
- 为什么是 TP:
- 与 Tool-A/Tool-B 对比:

### 6.2 FP 案例（建议 2-3 个，展示优化收益）

#### Case-FP-1: `DisconnectVsIOOperationRace` 误匹配
- 误报来源:
- 旧规则为何触发:
- 新规则如何抑制:
- 是否影响真实 TP:

#### Case-FP-2: `TimerCallbackVsFree` timer/workqueue 混淆
- 误报来源:
- 旧规则为何触发:
- `spawn_kind_is` 如何修复:
- 是否引入 FN 风险:

### 6.3 FN 案例（建议 1-2 个）

#### Case-FN-1: `TBD`
- 未召回原因分类：`location_mismatch` / `no_related_pattern` / `pattern_exists_but_missed`
- 可能改进方向:
- 为什么当前不直接放宽（误报风险）:

---

## 7. 威胁与有效性（Threats to Validity）

- **内部有效性**：LLM recall 匹配存在主观性，需要人工抽样复核。
- **外部有效性**：模块级结论未必可直接外推到全内核。
- **构造有效性**：findings-level precision 与 bug-level recall反映不同维度，需同时报告。
- **数据泄漏风险**：若 pattern 提取与评估模块重叠，会高估效果；需严格执行模块解耦。

---

## 8. 附录：填表说明

- 先填 `5.1` 和 `5.2` 的总量结果。
- 再填 `5.3` 的 pattern 级变化，突出“降 FP 不掉 recall”的证据链。
- 案例分析至少包含：1 个“优化成功降 FP”、1 个“仍有挑战的 FN”。

