# Focused Varname-Generalized Stage2 Snapshot

Date: 2026-06-23

This directory preserves one full 8-module detector-output snapshot for the
stage2 variable-name-generalized focused Linux pattern library.  It is kept as
a concrete output artifact for report-format inspection.  The paper-facing
100-instantiation aggregate recall/precision table is recorded separately in
`experiments/evaluation/paper_results.json`.

## Inputs

- Spec snapshot:
  `specs/linux_kernel_focused_varname_generalized_stage2_20260623/`
- Active spec copy at run time:
  `specs/linux_kernel_focused_varname_generalized/`
- Evaluation config:
  `experiments/evaluation/configs/paper_8module_eligible_config.json`
- Runtime result copied from:
  `experiments/evaluation/results/focused_varname_generalized_stage2_cross_20260623_v1/`

## Summary

- Targets: 8
- Eligible bugs: 63
- Aggregated findings: 52

Per-module distribution:

| Module | Findings |
| --- | ---: |
| `net/core` | 9 |
| `drivers/net_root` | 7 |
| `sound/core` | 22 |
| `drivers/usb/misc` | 4 |
| `net/tipc` | 5 |
| `net/xfrm` | 2 |
| `net/sctp` | 1 |
| `net/l2tp` | 2 |

The distribution matches the strict focused run and the stage1
variable-name-generalized run.
