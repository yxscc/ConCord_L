# UAFX Baseline Report

## 1) 实验说明

- 工具：`UAFX`
- 脚本：`experiments/baselines/run_uafx.sh`
- 数据集配置来源：`experiments/evaluation/module_eval_config.json`
- 本次已修复关键问题：按模块切换到对应有 bug 的 `git` 版本后再检测

## 2) 本次产物

- 检测汇总：`experiments/baselines/uafx/summary_20260323_204820.txt`
- 提取后的 findings：`experiments/baselines/uafx/uafx_findings.json`
- recall 分析：`experiments/baselines/uafx/uafx_recall_analysis.json`

## 3) 检测结果（UAFX）

### 3.1 编译/分析概览

- `drivers_net_root`：编译失败（`FAIL`）
- `net_tipc`：`73` 条 UAF 警告（分析耗时 `960s`）
- `net_core`：`0` 条 UAF 警告（`21s`）
- `drivers_usb_misc`：`19` 条 UAF 警告（`37s`）
- `net_l2tp`：`13` 条 UAF 警告（`2s`）
- `net_xfrm`：`1` 条 UAF 警告（`63s`）
- `sound_core`：`0` 条 UAF 警告（`1800s`，达到超时上限）
- `net_sctp`：`162` 条 UAF 警告（`10s`）

### 3.2 warnings 提取与去重

`extract_uafx_warnings.py` 提取结果：

- Raw warnings：`278`
- 去重后唯一 warnings：`66`

去重后各模块分布（`uafx_findings.json`）：

- `drivers_net_root`: `3`
- `drivers_usb_misc`: `3`
- `net_core`: `0`
- `net_l2tp`: `8`
- `net_sctp`: `42`
- `net_tipc`: `9`
- `net_xfrm`: `1`
- `sound_core`: `0`

## 4) Recall 分析结果（UAFX）

来源：`uafx_recall_analysis.json`

- 评估 UAF bugs 总数：`23`
- 命中（matched）数：`2`
- Recall：`2 / 23 = 8.7%`

### 4.1 命中的 bug

1. `net/tipc` - `SYZBOT-aae58876fb5a1fad`  
   - 匹配 findings：`[4, 5]`  
   - 置信度：`high`

2. `net/l2tp` - `SYZBOT-065d0fc357520c8f`  
   - 匹配 findings：`[1, 2, 3, 4, 5]`  
   - 置信度：`high`

## 5) 结果解读

- 修复版本切换后，UAFX 在 `net_tipc/net_l2tp/net_sctp` 等模块产生了有效告警，说明当前流程已经在对应历史版本上运行，而不是固定在单一版本。
- `net_core/sound_core` 本轮为 `0` findings，是 recall 偏低的重要原因之一。
- `drivers_net_root` 编译失败，需要后续单独定位编译参数/版本兼容问题。

