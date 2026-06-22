# Evaluation Folder Guide

This folder contains the Linux-kernel module evaluation pipeline, historical result artifacts, and frozen configs for paper reproduction.

## Current Layout

- `run_multi_target_eval.py`: runs ConCord across one or more configured modules and writes `results/<run_name>/summary.json`.
- `llm_recall_analyzer.py`: post-processes `report.json` files and scores recall against configured bug IDs.
- `module_eval_config.json`: current working config. Treat this as mutable and experimental.
- `configs/`: frozen or named configs that should not be overwritten during tuning.
- `results/`: historical run outputs. Keep existing run directories intact because many notes and recall files refer to them by name.
- `eval_*.log` and `llm_recall_analysis.log`: historical terminal logs kept for provenance.
- `EXPERIMENT_DESIGN_REPORT.md`: older design/report template; useful context, but some counts may predate the recovered paper bug set.

## Canonical Paper 8-Module Set

Use these files when reproducing the paper-style 8-module evaluation:

- `configs/paper_8module_eligible_config.json`: directly usable by the scripts. Its `bug_ids` are the recovered eligible ground-truth bugs, so the denominator is 63.
- `configs/paper_8module_bug_set.json`: provenance manifest with eligible and excluded bug IDs, raw counts, and exclusion counts.

Recovered repository artifacts agree on this accounting:

- 8 modules.
- 133 raw syzbot reports in the historical config from `aa381aa0`.
- 63 eligible bugs after excluding 70 external-fix or non-concurrency cases.
- The manuscript table says 64 total bugs; no saved repository artifact currently reproduces that exact denominator.

## Recommended Result Names

Use stable, descriptive names so future runs do not blend into older tuning experiments:

- `eval_paper_8module_eligible_<YYYYMMDD>` for the canonical 8-module eligible config.
- `eval_current_config_<YYYYMMDD>` for the current mutable config.
- `smoke_<module>_<YYYYMMDD>` for quick single-module or single-file checks.
- `dev_<topic>_<YYYYMMDD>` for exploratory pattern tuning.

## Reproduction Commands

List the canonical modules:

```bash
python3 experiments/evaluation/run_multi_target_eval.py \
  --config experiments/evaluation/configs/paper_8module_eligible_config.json \
  --list
```

Run the canonical 8-module evaluation:

```bash
python3 experiments/evaluation/run_multi_target_eval.py \
  --config experiments/evaluation/configs/paper_8module_eligible_config.json \
  --all \
  --output eval_paper_8module_eligible_YYYYMMDD
```

Run LLM recall analysis for that output:

```bash
python3 experiments/evaluation/llm_recall_analyzer.py \
  --config experiments/evaluation/configs/paper_8module_eligible_config.json \
  --results-dir experiments/evaluation/results/eval_paper_8module_eligible_YYYYMMDD \
  --output experiments/evaluation/results/eval_paper_8module_eligible_YYYYMMDD/llm_recall_analysis.json
```

## Historical Runs Worth Keeping

- `results/eval_full_8mod_20260322_134000`: full 8-module run, 133 raw bugs, 1195 findings, 63 eligible recall denominator.
- `results/eval_tighten_patterns_20260322`: full 8-module run after pattern tightening, 626 findings, 63 eligible denominator.
- `results/eval_compromise_20260323`: full 8-module compromise run, 276 findings, 63 eligible denominator.
- `results/eval_precision_opt_20260322`: full 8-module precision-optimized run, 204 findings but lower recall.
- `results/eval_round3_20260320_233801` and `eval_run_round3_20260320_233801.log`: useful for recovering the six non-current modules.
- `results/smoke_single_file_20260526_l2tp_core`: recent smoke run proving the core pipeline can execute.

## Maintenance Rules

- Do not overwrite `module_eval_config.json` when reproducing a frozen result; pass `--config` instead.
- Do not delete or rename historical `results/*` directories unless all notes that reference them are updated.
- Put new reusable configs under `configs/` and include enough metadata to explain the denominator.
- Keep tuning runs separate from paper reproduction runs by naming them with `dev_` or a clear experiment topic.
