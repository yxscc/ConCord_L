# Linux Kernel Paper100 Pattern Library

Date: 2026-06-24

This directory is the frozen Linux protocol-specification library used for the
paper-facing 8-module evaluation.

Composition:

- 48 focused Linux patterns copied from `specs/linux_kernel_focused_varname_generalized_stage2_20260623/`.
- 12 selected low-noise legacy Linux patterns in `legacy_low_noise_selected.concord`.
- 40 selected zero-output legacy Linux patterns in `legacy_silent_selected.concord`.
- `linux_kernel_topology.concord` is included for `use_topology: LinuxKernel`.

Total pattern count: 100.

The manifest in `manifest.json` records the included specification files.
Paper-facing aggregate results are recorded in
`experiments/evaluation/paper_results.json`.
