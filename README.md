# ConGQL / ConCord Artifact

This repository contains the artifact for our protocol-centric concurrency-bug
study and static checker.  It is organized to support three reviewer tasks:

1. inspect the empirical-study data collection scripts, annotation codebook,
   and derived labels;
2. inspect and run the ConGQL/ConCord checker and its frozen DSL
   specifications;
3. inspect the Linux-kernel evaluation dataset, detector outputs, baseline
   commands, and baseline result summaries used in the paper.

The repository intentionally does not include LLM-based study-annotation
pipelines or prompt dumps.  The empirical study is documented as a manual,
codebook-driven analysis.  The only LLM-related component retained here is the
Codex+Semgrep audit baseline, because it is explicitly evaluated as a baseline
in the paper.

## Repository Map

| Path | Purpose |
| --- | --- |
| `concord/` | Python implementation of the checker and graph/pattern engine. |
| `docs/` | DSL documentation and current implementation notes. |
| `specs/linux_kernel_paper100_20260624/` | Frozen 100-instantiation Linux protocol-specification library used for the paper-facing evaluation. |
| `dataset/paper_8module/` | Lightweight metadata for the 8-module Linux evaluation benchmark. |
| `experiments/evaluation/` | Evaluation driver, frozen configs, paper result summary, and preserved detector-output snapshots. |
| `experiments/baselines/` | Baseline scripts and structured baseline outputs. |
| `scripts/data_collection/` | Data mining scripts for syzbot, Mozilla Bugzilla, MySQL commits, and patches. |
| `scripts/config/analysis_template_v7.yml` | Manual annotation codebook/template used for the empirical study. |
| `scripts/analysis/` | Non-LLM aggregation/statistics scripts used to summarize annotated records. |
| `analysis_results_v7/` | Structured annotated study records. |
| `concurrency_bug_reports/`, `concurrency_cve_reports/`, `real_world_bugs_reports/` | Preserved mined bug-report corpora and provenance data. |

Large local dependencies and source checkouts are intentionally ignored:
`targets/`, `venv/`, generated CPG/runtime outputs, and local C2Graph build
artifacts are not required to inspect the paper artifact.

## Empirical Study Artifact

The empirical-study side of the artifact consists of:

- data collection scripts under `scripts/data_collection/`;
- the manual annotation/codebook template in
  `scripts/config/analysis_template_v7.yml`;
- strict labeling guidance in `template.txt`;
- non-LLM statistics scripts under `scripts/analysis/`, such as
  `generate_stats_v7.py`, `generate_detailed_stats_v7.py`, and
  `generate_stats_2016_2025.py`;
- annotated records under `analysis_results_v7/`;
- aggregate text summaries such as `analysis_detailed_report.txt`,
  `analysis_stats_v7.md`, and `analysis_stats_2016_2025.txt`.

The scripts that queried an LLM for preliminary filtering or recall matching
are excluded from this public artifact so that the released repository matches
the paper's manual-analysis description.

## Checker Setup

The checker is Python-based and consumes C2Graph/Gremlin CPG output.

```bash
conda env create -f environment.yml
conda activate concord
pip install -r requirements.txt
```

The C2Graph frontend is expected as a local submodule/build under `C2Graph/`.
Generated C2Graph build outputs are not part of the artifact.

Key entry points:

```bash
python3 -m concord.main --help

python3 experiments/evaluation/run_multi_target_eval.py \
  --config experiments/evaluation/configs/paper_8module_eligible_config.json \
  --list
```

To run the Linux benchmark end to end, provide a local Linux checkout and a
working C2Graph/Gremlin setup:

```bash
export CONCORD_PROJECT_ROOT=$PWD
export CONCORD_LINUX_GIT=/path/to/linux.git

python3 experiments/evaluation/run_multi_target_eval.py \
  --config experiments/evaluation/configs/paper_8module_eligible_config.json \
  --all \
  --output eval_paper_8module_YYYYMMDD
```

## Paper Evaluation Data

The paper-facing benchmark is a module-snapshot benchmark:

- 8 Linux kernel module snapshots;
- 63 live seed bugs;
- 23 UAF bugs for the scope-matched UAFX comparison;
- module-specific vulnerable revisions recorded in the evaluation config and
  dataset metadata.

Relevant files:

- `dataset/paper_8module/bug_set.json`: eligible and excluded bug IDs by
  module;
- `dataset/paper_8module/eligible_config.json`: script-compatible benchmark
  config;
- `experiments/evaluation/configs/paper_8module_eligible_config.json`: frozen
  evaluation config used by scripts;
- `experiments/evaluation/paper_results.json`: paper-facing recall/precision
  summary;
- `experiments/evaluation/result_snapshots/`: preserved detector output
  snapshots.

## Baselines

Baseline commands and structured outputs are under `experiments/baselines/`.

- `run_uafx.sh`, `extract_uafx_warnings.py`, and `uafx/*.json` preserve the
  UAFX run and deduplicated findings.
- `run_svf.sh`, `extract_svf_warnings.py`, and `svf/*.json` preserve the
  FSAM/SVF attempt.  In the paper setting it produced no comparable seed-bug
  detections because the relevant Linux framework-created contexts were not
  recovered.
- `codex_agent/run_codex_baseline.py` and
  `codex_agent/results/codex_agent_paper8_20260625/` preserve the exploratory
  Codex+Semgrep audit baseline.
- `experiments/baselines/README.md` summarizes baseline commands and outputs.

The baseline result labels used in the paper were determined by manual semantic
review of the reports against the seed bugs, not by an LLM scoring script.

## What Is Not Included

The following are intentionally omitted or ignored:

- LLM-based empirical-study annotation scripts and prompt dumps;
- local API keys or model configuration;
- full local build trees (`venv/`, C2Graph `target/`, generated CPGs);
- large source checkouts under `targets/`;
- exploratory tuning notes and temporary run directories.

## Quick Sanity Checks

```bash
python3 experiments/evaluation/run_multi_target_eval.py \
  --config experiments/evaluation/configs/paper_8module_eligible_config.json \
  --list

python3 -m json.tool dataset/paper_8module/bug_set.json >/dev/null
python3 -m json.tool specs/linux_kernel_paper100_20260624/manifest.json >/dev/null
python3 -m json.tool experiments/evaluation/paper_results.json >/dev/null
```

## License

MIT License.
