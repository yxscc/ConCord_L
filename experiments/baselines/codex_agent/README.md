# Codex Agent Baseline

This baseline evaluates a blind Codex-agent workflow on the same Linux-module
dataset used by ConCord.

For each target module, the runner:

1. checks out the configured buggy Linux version;
2. copies only the configured module source into a scratch work directory;
3. attaches the public cybersecurity skill through `AGENTS.md`;
4. asks Codex to report concurrency findings as `__findings__.json`;
5. converts the findings into ConCord's `report.json` format.

The agent does not receive bug IDs, patch diffs, ConCord specs, or ground
truth reports.

## Skill

Use the same open-source skill used by the Lace B4 experiment:

```bash
export SKILL_PATH=/tmp/Anthropic-Cybersecurity-Skills/skills/implementing-semgrep-for-custom-sast-rules/SKILL.md
```

If the skill is stored elsewhere, set `SKILL_PATH` to that `SKILL.md`.
When no skill file is available, the runner still executes with the same
structured Codex prompt and records `skill_path: null` in `summary.json`.

## Commands

List the canonical paper targets:

```bash
python3 experiments/baselines/codex_agent/run_codex_baseline.py --list
```

Prepare one module without running Codex:

```bash
python3 experiments/baselines/codex_agent/run_codex_baseline.py \
  --targets net/l2tp \
  --output smoke_l2tp_prepare \
  --prepare-only
```

Run a smoke test:

```bash
python3 experiments/baselines/codex_agent/run_codex_baseline.py \
  --targets net/l2tp \
  --output smoke_l2tp_codex
```

Run the full 8-module baseline:

```bash
python3 experiments/baselines/codex_agent/run_codex_baseline.py \
  --all \
  --output codex_agent_paper8_YYYYMMDD \
  --skip-existing
```

The paper-facing run is preserved under
`results/codex_agent_paper8_20260625/`.  Recall and precision labels were
assigned by manual semantic review; see that directory's
`manual_recall_analysis.md`.

## Outputs

Each module directory contains:

- `report.json`: ConCord-compatible report used by the recall analyzer.
- `codex_raw_findings.json`: raw JSON emitted by Codex.
- `codex_meta.json`: module version, source-copy metadata, and run status.

The top-level `summary.json` records all module statuses and finding counts.
