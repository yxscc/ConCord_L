# Evaluation Configs

This directory stores named configs and bug-set manifests that should remain stable across tuning runs.

- `paper_8module_eligible_config.json`: script-compatible config for the paper 8-module eligible ground truth. `bug_ids` contains only eligible live bugs, so `run_multi_target_eval.py` uses a 63-bug denominator.
- `paper_8module_bug_set.json`: non-runtime manifest that records eligible and excluded bug IDs, raw counts, and provenance.

The default `../module_eval_config.json` is the current working config and may change as experiments evolve. Prefer passing `--config experiments/evaluation/configs/<name>.json` when reproducing a frozen result.
