# ConCord Evaluation Framework

评估 ConCord 并发缺陷检测工具的召回率和精确度。

## 目录结构

```
evaluation/
├── README.md                    # 本文件
├── EVALUATION_PROGRESS.md       # 详细进度日志和分析记录
├── module_eval_config.json      # 模块配置（bug 数据集、版本、路径）
├── run_module_eval.py           # 单模块评估脚本
├── run_multi_target_eval.py     # 多目标评估脚本
├── llm_recall_analyzer.py       # LLM 召回分析
├── filter_concurrency_bugs.py   # 并发 bug 筛选工具
├── analyze_module_bugs.py       # 模块 bug 分析工具
├── generate_module_dataset.py   # 数据集生成工具
└── results/                     # 评估结果输出
```

## 快速开始

### 1. 单模块评估

```bash
# 评估 net/core 模块
python3 run_module_eval.py --module net/core

# 评估 drivers/net 根目录文件
python3 run_module_eval.py --module drivers/net_root

# 列出可用模块
python3 run_module_eval.py --list
```

### 2. 多目标评估

```bash
# 同时评估多个模块
python3 run_multi_target_eval.py --targets net/core drivers/net_root

# 按分类评估（如所有网络模块）
python3 run_multi_target_eval.py --category network

# 评估所有已配置模块
python3 run_multi_target_eval.py --all

# 列出可用目标
python3 run_multi_target_eval.py --list
```

### 3. LLM 召回分析

```bash
# 分析多目标结果
python3 llm_recall_analyzer.py \
    --results-dir results/multi_eval_20260316_195615 \
    --output results/multi_eval_20260316_195615/llm_recall_analysis.json

# 分析单模块结果
python3 llm_recall_analyzer.py \
    --report results/module_eval_xxx/net_core/report.json \
    --module net/core \
    --output analysis.json

# 预览分析内容（不调用 LLM）
python3 llm_recall_analyzer.py --results-dir results/xxx --output out.json --dry-run
```

## 模块配置

`module_eval_config.json` 定义了各模块的评估参数：

```json
{
  "module": "drivers/net_root",
  "target_path": "drivers/net",
  "root_files_only": true,
  "version": "8a2094d679d9",
  "version_date": "2022-01-10",
  "expected_bugs": 8,
  "bug_ids": ["SYZBOT-xxx", ...]
}
```

| 字段 | 说明 |
|------|------|
| `module` | 模块标识符 |
| `target_path` | Linux 仓库中的实际路径 |
| `root_files_only` | 是否只分析根目录文件（不含子目录） |
| `version` | Git commit hash |
| `version_date` | Commit 日期 |
| `bug_ids` | 预期 bug ID 列表（来自 syzbot） |

## 当前评估状态

| 模块 | LOC | Bugs | 召回率 | 状态 |
|------|-----|------|--------|------|
| `net/core` | 82K | 16 | 75.0% (12/16) | ✅ Done |
| `drivers/net` (root) | 44K | 8 | 62.5% (5/8) | ✅ Done |
| **Total** | **126K** | **24** | **70.8% (17/24)** | |

### 未召回原因

- **DataRace (6)**: DSL 缺少 `mem_read`/`mem_write` selector
- **跨模块 UAF (1)**: 复杂回调链触发的 UAF

详见 `EVALUATION_PROGRESS.md`。

## 评估流程

```
1. 配置模块 (module_eval_config.json)
   ↓
2. 运行检测 (run_module_eval.py / run_multi_target_eval.py)
   - 自动 checkout 到指定 git 版本
   - 运行 ConCord 检测
   - 生成 report.json（已聚合去重）
   ↓
3. LLM 召回分析 (llm_recall_analyzer.py)
   - 对每个 bug 询问是否被 findings 覆盖
   - 输出召回统计
   ↓
4. 更新进度 (EVALUATION_PROGRESS.md)
```

## 输出文件

评估结果保存在 `results/` 目录：

```
results/multi_eval_20260316_xxx/
├── summary.json           # 汇总统计
├── net_core/
│   ├── output.txt         # 检测日志
│   ├── report.json        # 检测报告（已聚合）
│   └── report.sarif       # SARIF 格式报告
├── drivers_net_root/
│   ├── output.txt
│   ├── report.json
│   └── report.sarif
└── llm_recall_analysis.json  # LLM 召回分析结果
```

## 添加新模块

1. 在 `module_eval_config.json` 添加配置
2. 确保 bug 报告存在于 `concurrency_bug_reports/syzbot/`
3. 运行评估并更新 `EVALUATION_PROGRESS.md`

## 已知限制

- **DataRace bugs**: 需要字段级内存访问检测（`mem_read`/`mem_write`），当前 DSL 不支持
- **跨模块 bugs**: patch 涉及多个子系统的 bug 可能无法单独检测
- **时序敏感**: bug 必须在指定 commit 版本存在
