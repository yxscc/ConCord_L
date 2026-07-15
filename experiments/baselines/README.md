# Baseline Artifact

This directory contains the baseline commands and structured outputs used for
the paper evaluation.

## Quantitative Baselines

- **UAFX**: scope-matched static UAF analyzer.  Use `run_uafx.sh` to run the
  tool and `extract_uafx_warnings.py` to normalize its reports.  Preserved
  outputs are in `uafx/uafx_findings.json` and
  `uafx/uafx_recall_analysis.json`.
- **Codex+Semgrep audit baseline**: exploratory LLM-assisted audit baseline.
  The runner is in `codex_agent/run_codex_baseline.py`, and the preserved
  paper-facing output is in
  `codex_agent/results/codex_agent_paper8_20260625/`.

Baseline labels reported in the paper were assigned by manual semantic review
against the seed bugs.

## Attempted Static Tools

We also ran the FSAM/SVF scripts preserved in this directory.  Under the
paper's code-only Linux-module setting, this pipeline produced no comparable
seed-bug detections because the relevant Linux framework-created execution
contexts were not recovered.  The run scripts and extracted outputs are kept
for provenance in `run_svf.sh`, `extract_svf_warnings.py`, and `svf/*.json`.

RacerD/RacerF scripts are retained as attempted tooling, but they likewise do
not produce comparable kernel-module reports under this setting.  Related
static UAF tools such as Canary, RADER, and DCUAF/UACAD-style systems were not
publicly usable for our benchmark configuration, so they are discussed as
scope or availability limits rather than quantitative baselines.

Dynamic testing tools have a different scope: they require executable
workloads, kernel configurations, and schedule/execution coverage.  CONGQL is
evaluated as a source-level static checker over module snapshots, so dynamic
testing tools are not used as quantitative baselines.

## Commands

Run the combined detection/extraction wrapper:

```bash
bash experiments/baselines/run_all_baselines.sh
```

Run individual baselines:

```bash
bash experiments/baselines/run_uafx.sh
python3 experiments/baselines/extract_uafx_warnings.py

bash experiments/baselines/run_svf.sh
python3 experiments/baselines/extract_svf_warnings.py

python3 experiments/baselines/codex_agent/run_codex_baseline.py --list
```

The scripts assume the same local Linux checkout and tool installations used by
the evaluation environment.  Preserved JSON outputs are included so reviewers
can inspect the baseline reports without rerunning every tool.
