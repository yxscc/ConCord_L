# Evaluation Folder Guide

This folder contains the Linux-kernel module evaluation pipeline, historical result artifacts, and frozen configs for paper reproduction.

## Current Layout

- `run_multi_target_eval.py`: runs ConCord across one or more configured modules and writes `results/<run_name>/summary.json`.
- `module_eval_config.json`: current working config. Treat this as mutable and experimental.
- `configs/`: frozen or named configs that should not be overwritten during tuning.
- `result_snapshots/`: preserved paper-facing detector-output snapshots.
- `results/`: local historical run outputs. These are ignored by default because they can be large and machine-specific.
- `eval_*.log`: historical terminal logs kept for provenance.
- `EXPERIMENT_DESIGN_REPORT.md`: older design/report template; useful context, but some counts may predate the recovered paper bug set.

## Canonical Paper 8-Module Set

Use these files when reproducing the paper-style 8-module evaluation:

- `configs/paper_8module_eligible_config.json`: directly usable by the scripts. Its `bug_ids` are the recovered eligible ground-truth bugs, so the denominator is 63.
- `configs/paper_8module_bug_set.json`: provenance manifest with eligible and excluded bug IDs, raw counts, and exclusion counts.
- `paper_results.json`: paper-facing recall/precision summary.

The benchmark is a module-snapshot benchmark:

- 8 modules.
- 63 eligible live bugs after excluding external-fix or non-concurrency cases.
- 23 UAF bugs for the UAFX scope-matched comparison.
- Each module has its own Linux revision; a seed bug is live when its introducing commit is present and its fixing commit is absent.

Analyzer outputs are not used to choose the live bug set.  Recall and
precision labels in the paper were assigned by manual semantic review of
detector reports against the seed bugs.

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
