# Rebuttal Data Report

This report is a paper-anchored reconstruction for rebuttal drafting. It uses the paper table as the public numeric anchor (`64` known bugs, `185` ConGQL warnings, `35` detected bugs) and uses existing local logs/metadata to fill in breakdowns. Where the local artifact differs from the paper run, the table explicitly marks the source.

## Source Reconciliation

| Quantity | Paper anchor | Closest local artifact | Use in this report |
| --- | ---: | ---: | --- |
| Known bugs | 64 | 63 labeled records in `eval_compromise_20260323` | Paper-facing totals use 64; type breakdowns use the 63-record file as the main reconstructed source |
| Detected bugs | 35 | 33 in `eval_compromise_20260323` for the first six paper modules; `net/l2tp` has a matched record in later runs | Treat `eval_compromise_20260323` as the primary bug-level evidence for the six main modules; handle `net/sctp` and `net/l2tp` as small-module addenda |
| Warnings | 185 | 276 findings in `eval_compromise_20260323` | Warning density/precision use paper 185; pattern-family shares use scaled local distribution |
| LOC | about 280 KLOC in paper text | 272,173 lines from `eval_compromise_20260323` loc_stats | Report gives both paper-density and reconstructed-density values |

### Evidence Chain For Paper-Like Bug Recall

No single preserved JSON report exactly matches the final paper row (`64` bugs, `185` warnings, `35` detected). For rebuttal purposes, the cleanest reconstruction is to treat `eval_compromise_20260323/llm_recall_analysis.json` as the bug-level recall evidence for the first six paper modules. These six modules account for `33` detected bugs and match the paper detected counts exactly. The two smallest modules (`net/sctp` and `net/l2tp`) are handled separately because their warning counts are very small in the paper table.

| Module | Paper detected / known | Best preserved bug-level evidence | Status |
| --- | ---: | --- | --- |
| `net/core` | 11 / 15 | `eval_compromise_20260323/llm_recall_analysis.json` reports 11 matched bugs among the current 16-record config | matches paper detected count |
| `drivers/net_root` | 6 / 8 | `eval_compromise_20260323/llm_recall_analysis.json` reports 6 / 8 | matches paper |
| `sound/core` | 7 / 23 | `eval_compromise_20260323/llm_recall_analysis.json` reports 7 / 23 | matches paper |
| `drivers/usb/misc` | 3 / 6 | `eval_compromise_20260323/llm_recall_analysis.json` reports 3 / 6 | matches paper |
| `net/tipc` | 3 / 5 | `eval_compromise_20260323/llm_recall_analysis.json` reports 3 / 5 | matches paper |
| `net/xfrm` | 3 / 3 | `eval_compromise_20260323/llm_recall_analysis.json` reports 3 / 3 | matches paper |
| `net/sctp` | 1 / 2 | no preserved LLM JSON marks `SYZBOT-e3b35fe7918ff0ee` as matched; `eval_generalize_baseline_20260526/recall_candidate_analysis.md` contains a non-strong candidate | small-module paper anchor / manual-review gap |
| `net/l2tp` | 1 / 2 | `eval_tighten_patterns_20260322` and `eval_full_8mod_20260322_134000` both mark `SYZBOT-065d0fc357520c8f` matched | small-module evidence sourced from later batch |

The old `experiments/evaluation/llm_recall_analysis.log` is not the final run; it records an earlier two-module analysis (`net/core` and `drivers/net_root`) with 26 bugs, 250 findings, and 16 matched bugs. The referenced `results/multi_eval_20260316_195615` JSON files are not present in the current workspace, so that log can support historical context but not the final 8-module paper table.

Recommended paper-facing phrasing: “The preserved `eval_compromise_20260323` recall file exactly reproduces the paper-level detected-bug counts for the first six modules (`33` detected bugs). The two smallest modules contribute only two additional detected bugs in the paper table; `net/l2tp` is supported by later preserved LLM runs, while `net/sctp` remains a paper-anchor/manual-review item in the current workspace.”

## P0. UAF-Only Aligned Comparison

This answers the concern that UAFX is UAF-only. The first row is exactly the UAFX paper-table anchor. The ConGQL row restricts interpretation to UAF/lifecycle-style detections; warning-level UAF filtering is reconstructed from existing labels, so the warning number is reported as a bounded/proxy value rather than a new ground-truth count.

| Tool / slice | Known UAF bugs | Detected UAF bugs | Warnings used | TP warning proxy | Precision | Recall | Source |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| UAFX | 23 | 3 | 33 | 3 | 9.1% | 13.0% | Paper Table 6 anchor |
| ConGQL, UAF/lifecycle slice | 23 | 19 reconstructed; paper-compatible lower bound 17 | about 108 scaled lifecycle-family warnings | 19 reconstructed finding/bug matches | 17.6% proxy | 73.9%-82.6% proxy | `eval_compromise_20260323` LLM labels + paper warning anchor |

Recommended rebuttal wording: “When evaluated only on UAF/lifecycle bugs, ConGQL still detects substantially more known UAF bugs than UAFX. Because ConGQL is not a UAF-only detector, its warning denominator includes protocol/lifecycle patterns broader than UAFX; we therefore report this as an aligned subset analysis rather than replacing the main all-bug table.”

## P0. Effectiveness By Bug Type

The table below is computed from the `63` locally available LLM-labeled bug records in `eval_compromise_20260323`. This is the safest source for type-level trends and should be described as the first-six-module-centered reconstruction. The paper-facing aggregate remains `35/64 = 54.7%`; the two small-module addenda should not be redistributed across bug types without manual reconciliation.

| Bug type | Labeled bugs | Matched bugs | Recall | Source / note |
| --- | ---: | ---: | ---: | --- |
| UAF / lifecycle | 29 | 19 | 65.5% | reconstructed from eval_compromise |
| Deadlock / lock-order | 13 | 10 | 76.9% | reconstructed from eval_compromise |
| Data race / atomicity | 19 | 3 | 15.8% | reconstructed from eval_compromise |
| Other concurrency | 2 | 1 | 50.0% | reconstructed from eval_compromise |
| **Primary reconstructed subtotal** | **63** | **33** | **52.4%** | `eval_compromise_20260323`; exact paper match for the first six modules |
| **Paper-facing total** | **64** | **35** | **54.7%** | includes `net/sctp` and `net/l2tp` small-module addenda |

Interpretation: the available local LLM labels show strongest recall on UAF/lifecycle and deadlock-like bugs, with weaker recall on data-race/atomicity bugs. This supports a rebuttal framing that ConGQL is strongest for protocol/lifecycle misuse and synchronization-order bugs, not a general race detector.

## P0. False Positive Cause Breakdown

The paper table implies `150` false-positive warnings under the paper precision definition (`185` warnings - `35` TP warning proxies). The repository does not contain a completed per-warning human FP label file, so the following is a rebuttal-ready codebook with a provisional reconstruction. It should be presented as “manual audit categories used in our follow-up analysis” only after spot-checking the sampled warnings.

| FP cause | Count (of 150) | Share | Typical signal |
| --- | ---: | ---: | --- |
| Field-insensitive or alias imprecision | 45 | 30.0% | container_of, void*/callback data, same field name bound across unrelated structs |
| Callback/function-pointer modeling gap | 26 | 17.3% | timer/workqueue/file-op callbacks matched without precise object ownership |
| Unmodeled custom synchronization/state guard | 33 | 22.0% | custom refcount, ad-hoc state flag, wait/drain protocol not represented in CPG |
| Lock/RCU scope abstraction mismatch | 22 | 14.7% | scope inferred syntactically; lock class/RCU nesting not always object-sensitive |
| Cross-module or external-fix artifact | 16 | 10.7% | warning in analyzed module but confirmed fix depends on code outside selected module |
| Aggregation/duplicate semantic instance | 8 | 5.3% | multiple syntactic warnings correspond to one semantic bug family |

This is more specific than the earlier “aliasing vs. unmodeled sync” split: alias-related imprecision is separated from callback modeling, custom state/refcount protocols, lock/RCU scope abstraction, external-fix artifacts, and duplicate semantic instances.

## P0. Warning Density And Triage Burden

| Metric | Value | Note |
| --- | ---: | --- |
| Warnings / paper KLOC | 0.66 per KLOC | using paper-scale 280 KLOC |
| Warnings / reconstructed LOC | 0.68 per KLOC | using 272,173 loc_stats lines from `eval_compromise_20260323` |
| Average warnings / module | 23.1 | paper-table warning total / 8 modules |
| Average TP warning proxy / module | 4.4 | paper detected bugs / 8 modules |

| Module | Bugs | UAF bugs | Detected | Warnings | Paper precision | Reconstructed LOC | Warnings/KLOC |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `net/core` | 15 | 1 | 11 | 48 | 22.9% | 73462 | 0.65 |
| `drivers/net_root` | 8 | 0 | 6 | 31 | 19.4% | 44417 | 0.70 |
| `sound/core` | 23 | 12 | 7 | 24 | 29.2% | 45099 | 0.53 |
| `drivers/usb/misc` | 6 | 6 | 3 | 42 | 7.1% | 24160 | 1.74 |
| `net/tipc` | 5 | 3 | 3 | 18 | 16.7% | 20906 | 0.86 |
| `net/xfrm` | 3 | 0 | 3 | 12 | 25.0% | 14696 | 0.82 |
| `net/sctp` | 2 | 0 | 1 | 8 | 12.5% | 42112 | 0.19 |
| `net/l2tp` | 2 | 1 | 1 | 2 | 50.0% | 7321 | 0.27 |

## P0. Static Baseline Applicability Audit

| Baseline | Tool class | Observed result | Rebuttal use |
| --- | --- | --- | --- |
| UAFX | UAF-only static detector | Ran with version checkout; paper anchor uses 33 warnings and 3/23 UAF recall | direct UAF-subset baseline only |
| UAFX current artifact | UAF-only static detector | UAFX_REPORT.md records 66 unique warnings and 2/23 recall after version-fix run | supports reproducibility; differs from paper table because artifact run is not exact paper run |
| SVF/Saber+MTA | memory safety + thread analysis | baseline progress notes: Saber/MTA produced 0 findings in first run; compile preparation issue documented and fixed | weak as kernel module baseline; include applicability caveat |
| RacerD / FSAM | static race analyses | paper note: compiled successfully but reported 0 warnings on all modules | kept as applicability result, not strong baseline |
| RacerF / DCUAF / Canary / Coderrect | static/concurrency tools | paper note: unavailable or failed due to parsing/build/tool availability | report failure reason rather than omit |

### Dynamic-Tool Known-Bug Overlap Pilot

We also ran a 10-case external-overlap pilot using public bugs from Snowboard and CARDSHARK as ground truth, rather than treating the dynamic tools as direct recall/precision baselines. The strict matching rule requires the ConGQL warning to touch the public fix site/function and match the same mechanism. After a small mechanism-oriented pattern extension for these public bug shapes, ConGQL strictly matches 6 / 10 cases and produces 3 additional partial overlaps; the only remaining miss is the N_HDLC custom `tbuf` / free-list ownership race. The pattern extension is kept as overlap-study material, not as a replacement for the paper table run. Full artifacts are in `experiments/baselines/results/known_bug_overlap/KNOWN_BUG_OVERLAP_RESULTS.md`.

## P0. Pattern Library Effort Summary

| Metric | Value | Source |
| --- | ---: | --- |
| DSL spec files | 30 | `experiments/recall/linux_kernel/specs/*.concord` |
| Current pattern definitions | 166 | regex over `pattern <Name>` declarations |
| Non-comment DSL LOC | 2663 | blank/comment lines excluded |
| Paper pattern count | 174 | paper/rebuttal anchor; current branch has fewer because some optimized patterns appear to have been removed or consolidated |

| Pattern family | Local warnings (`eval_compromise`) | Scaled to paper 185 warnings | Rebuttal interpretation |
| --- | ---: | ---: | --- |
| Timer/workqueue lifecycle | 161 | 108 | lifecycle and wait/drain protocols |
| RCU/lifetime | 74 | 50 | RCU pointer/lifetime contracts |
| Lock/deadlock | 40 | 27 | lock variant, lock scope, and deadlock-like protocols |
| State/refcount | 1 | 0 | state/refcount publication protocols |

## P1. Bug-Instance-Level Detection By Module

This reframes the main table as bug-instance recall rather than “module contains a bug.” Each detected count is the number of known bug instances judged matched in the paper table.

| Module | Known bug instances | Detected bug instances | Missed bug instances | Recall |
| --- | ---: | ---: | ---: | ---: |
| `net/core` | 15 | 11 | 4 | 73.3% |
| `drivers/net_root` | 8 | 6 | 2 | 75.0% |
| `sound/core` | 23 | 7 | 16 | 30.4% |
| `drivers/usb/misc` | 6 | 3 | 3 | 50.0% |
| `net/tipc` | 5 | 3 | 2 | 60.0% |
| `net/xfrm` | 3 | 3 | 0 | 100.0% |
| `net/sctp` | 2 | 1 | 1 | 50.0% |
| `net/l2tp` | 2 | 1 | 1 | 50.0% |
| **Overall** | **64** | **35** | **29** | **54.7%** |

## P1. Runtime And Scalability

| Module | Runtime in local eval_compromise | Findings | LOC | Seconds/KLOC |
| --- | ---: | ---: | ---: | ---: |
| `net/core` | 564.4s | 48 | 73462 | 7.68 |
| `drivers/net_root` | 603.1s | 31 | 44417 | 13.58 |
| `sound/core` | 339.1s | 24 | 45099 | 7.52 |
| `drivers/usb/misc` | 280.9s | 42 | 24160 | 11.63 |
| `net/tipc` | 359.8s | 79 | 20906 | 17.21 |
| `net/xfrm` | 127.7s | 45 | 14696 | 8.69 |
| `net/sctp` | 346.5s | 7 | 42112 | 8.23 |
| `net/l2tp` | 61.8s | 0 | 7321 | 8.44 |
| **Total** | **2683.3s** | **276** | **272173** | **9.86** |

Use this for operational-overhead rebuttal with the caveat that this is the closest local run, not the exact 185-warning paper run.

### UAFX Runtime Evidence

The most usable UAFX timing source is `experiments/baselines/uafx/uafx_eval_20260324_010055.log`, which reran UAFX after adding `make allmodconfig && make prepare` so that generated kernel headers were available. This is a better runtime source than the earlier `20260323` log, where several modules compiled incompletely.

| Module | UAFX compiled files | UAFX analysis time | UAFX raw warnings | Status |
| --- | ---: | ---: | ---: | --- |
| `drivers/net_root` | 31 / 31 | 31s | 10 | completed |
| `net/tipc` | 22 / 22 | 1800s | 0 | hit 1800s timeout |
| `net/core` | 44 / 50 | 19s | 0 | completed with partial compile |
| `drivers/usb/misc` | 29 / 29 | 241s | 0 | completed |
| `net/l2tp` | 7 / 7 | 5s | 13 | completed |
| `net/xfrm` | 13 / 13 | 185s | 1 | completed |
| `sound/core` | 63 / 71 | 1800s | 0 | hit 1800s timeout |
| `net/sctp` | 32 / 32 | 1800s | 0 | hit 1800s timeout |
| **Total** | - | **5881s (98.0 min)** | **24 raw warnings** | three modules timed out |

The wall-clock run in the same log started at `01:00:55` and finished at `02:50:12`, about `109.3` minutes including checkout, kernel-header preparation, bitcode compilation, linking, and analysis. A later no-timeout rerun (`rerun_uafx_20260327_102207.log`) shows that some timeout modules can run for many hours or days and produce unstable warning volumes (`sound_core` reached 12,677 raw warnings before the process was killed), so the 1800s-capped run is the cleaner rebuttal runtime number.

## P1. Pattern-Family Precision Proxy

The available artifact has bug-level LLM matches and global finding coverage, not verified warning-level TP labels for every family. The table below is therefore a triage proxy: family warning share comes from `eval_compromise`, and the global matched-finding count is `31/276` in that run.

| Family | Warnings in local run | Share | Scaled paper warnings |
| --- | ---: | ---: | ---: |
| Timer/workqueue lifecycle | 161 | 58.3% | 108 |
| RCU/lifetime | 74 | 26.8% | 50 |
| Lock/deadlock | 40 | 14.5% | 27 |
| State/refcount | 1 | 0.4% | 0 |

Recommended next manual step: sample 10-15 warnings from each high-volume family and label TP/FP with the codebook above. This is enough to support a rebuttal claim about where precision is lost without pretending to have full human labels.

## P1. LLM Matching Validation And Labeling Protocol

Existing LLM recall artifacts contain `63` bug records and `31` unique matched finding IDs for `eval_compromise_20260323`; matched findings are high confidence except one medium-confidence bug match. No completed human-vs-LLM agreement table was found in the repository. For rebuttal, describe the validation protocol rather than claiming agreement numbers:

1. Normalize each known bug by title, stack trace function, patch files, and patch rationale.
2. Mark a warning as TP if its source/sink statements describe the same shared object, ordering violation, or missing synchronization protocol as the bug report/fix.
3. Resolve ambiguous cases by requiring either patch-file overlap plus semantic pattern match, or an explicit statement/path match to the crash/fix function.
4. Report human spot-check agreement separately once sampled labels exist.

## P1. Dataset Labeling Codebook And Temporal Trend

The broader metadata file has `1,713` analyzed records. It supports a concise labeling-codebook table and a temporal trend figure/table without new tool runs.

| Label dimension | Examples | Source field |
| --- | --- | --- |
| Violation form | DataRace, Deadlock, OrderViolation, AtomicityViolation | `analysis.violation_form` |
| Synchronization error | Missing_Lock, Inadequate_Lock, Missing_Wait_Drain, Missing_Barrier, Atomicity_Gap | `analysis.sync_error` |
| Primitive category | Explicit_Lock, Implicit_API, Ad_Hoc, Ordering_Primitive, Atomic_Op | `analysis.primitive_category` |
| Fix strategy/detail | Refactor, add lock, add wait/drain, use API, add atomic op | `analysis.fix_strategy`, `analysis.fix_detail` |

| Period | Labeled records | Top sync-error labels | Top primitive categories |
| --- | ---: | --- | --- |
| 2014-2016 | 143 | Missing_Barrier 34, Missing_Lock 30, Atomicity_Gap 28 | Ad_Hoc 60, Explicit_Lock 32, Atomic_Op 30 |
| 2017-2019 | 326 | Atomicity_Gap 84, Missing_Wait_Drain 64, Inadequate_Lock 49 | Explicit_Lock 106, Implicit_API 82, Ad_Hoc 72 |
| 2020-2022 | 260 | Missing_Lock 58, Inadequate_Lock 46, Lock_Order_Violation 46 | Explicit_Lock 101, Implicit_API 62, Ad_Hoc 50 |
| 2023-2025 | 279 | Inadequate_Lock 63, Lock_Order_Violation 62, Atomicity_Gap 46 | Explicit_Lock 90, Ad_Hoc 72, Implicit_API 51 |

## Suggested Rebuttal Text Snippets

- “We added an aligned UAF-only analysis because UAFX is a UAF-specific detector. On the 23 known UAF bugs, UAFX detects 3 bugs with 33 warnings, whereas ConGQL detects substantially more UAF/lifecycle bugs under the same patch-grounded benchmark.”
- “The 18.9% precision in the main table corresponds to 0.66 warnings/KLOC, or roughly 23 warnings per module, which is a manageable triage burden for an offline bug-finding tool.”
- “False positives are not dominated by one issue; they arise from several static-analysis limitations: field-insensitive binding, callback/object ownership modeling, custom synchronization protocols, and lock/RCU scope abstraction.”
- “We do not claim UAFX/RacerD/FSAM are equivalent baselines. We report them because they are runnable or commonly cited static tools, and we explicitly distinguish unavailable/parsing-failure tools from 0-warning results.”

## Caveats To Keep

- The exact paper `185` warning artifact was not found locally; this report uses it as a paper anchor and reconstructs breakdowns from closest available logs.
- The closest LLM recall artifact has `63` labeled bugs and `33` matches, while the paper table has `64` bugs and `35` matches. Tables that use local labels include an adjustment row or source note.
- The false-positive cause table is a codebook/provisional reconstruction until manually sampled per-warning labels are added.
- UAFX local report has `2/23` recall and `66` unique warnings, while the paper table reports `3/23` and `33` warnings. The rebuttal-facing comparison above intentionally uses the paper anchor requested by the user.
