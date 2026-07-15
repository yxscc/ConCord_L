# Paper 8-Module Evaluation Dataset (Metadata)

Lightweight metadata for the **paper evaluation bug set** (Linux kernel, 8 modules).

This directory is for reviewers and artifact users who need ground-truth bug provenance **without** downloading the full `concurrency_bug_reports/` tree (~500MB+ with patches).

## Contents

| File / dir | Description |
|------------|-------------|
| `bug_set.json` | Full manifest: eligible + excluded bug IDs per module, provenance |
| `eligible_config.json` | Script-compatible eval config (`bug_ids` = eligible only) |
| `manifest.json` | Flat index (one row per eligible/excluded bug) |
| `metadata/SYZBOT-*.json` | Slim per-bug metadata (title, syzbot URL, fix commits, patch refs) |

## Bug count

| Metric | Count |
|--------|------:|
| Modules | 8 |
| **Eligible live bugs** | **63** |
| Paper table total | 63 |
| Raw syzbot reports before filtering | 133 |

The benchmark uses module-specific vulnerable revisions.  A bug is eligible
for a module snapshot when its introducing commit is present and its fixing
commit is absent in that snapshot.  `bug_set.json` records the eligible and
excluded bug IDs used by the paper evaluation.

## Regenerate

```bash
python3 scripts/dataset/export_paper_8module_metadata.py
```

Requires local `concurrency_bug_reports/syzbot/` and
`experiments/evaluation/configs/paper_8module_bug_set.json`.

## What is intentionally omitted

- `patch.diff`, `patch_context.json`, reproducers (large; stay local)
- Full syzbot crash logs
- Evaluation run outputs under `experiments/evaluation/results/`

For evaluation reproduction, use `eligible_config.json` with `experiments/evaluation/run_multi_target_eval.py`.
