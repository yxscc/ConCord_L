#!/usr/bin/env python3
"""
Module-level MySQL ConCord evaluation runner.

This script mirrors the Linux recall workflow, but keeps MySQL targets small by
running ConCord on the module paths listed in
experiments/recall/mysql/mysql_sample_manifest.json.

It does not start any long-running service by itself. Gremlin/C2Graph ownership
is still controlled by concord/main.py and the surrounding environment.
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from datetime import datetime
from pathlib import Path
from typing import Any


PROJECT_ROOT = Path("/home/ConCord")
DEFAULT_MYSQL_ROOT = PROJECT_ROOT / "targets" / "mysql.git"
MANIFEST = PROJECT_ROOT / "experiments" / "recall" / "mysql" / "mysql_sample_manifest.json"
SPECS_DIR = PROJECT_ROOT / "experiments" / "recall" / "mysql" / "specs"
TOPOLOGY = SPECS_DIR / "mysql_server_topology.concord"
RESULTS_DIR = PROJECT_ROOT / "experiments" / "evaluation" / "results"


def load_manifest() -> dict[str, Any]:
    with open(MANIFEST, "r", encoding="utf-8") as f:
        return json.load(f)


def spec_files(sample: dict[str, Any], all_specs: bool = False) -> list[Path]:
    if all_specs:
        return sorted(p for p in SPECS_DIR.glob("*.concord") if p.name != TOPOLOGY.name)
    family = sample.get("family", "")
    if not family:
        return []
    return [SPECS_DIR / f"{family}.concord"]


def checkout_ref(repo: Path, ref: str, dry_run: bool) -> None:
    cmd = ["git", "checkout", ref]
    if dry_run:
        print(" ".join(cmd))
        return
    subprocess.run(cmd, cwd=repo, check=True)


def run_sample(
    sample: dict[str, Any],
    mysql_root: Path,
    output_root: Path,
    skip_c2graph: bool,
    all_specs: bool,
    dry_run: bool,
) -> int:
    target = mysql_root / sample["module_target"]
    out_dir = output_root / sample["id"]
    cmd = [
        sys.executable,
        str(PROJECT_ROOT / "concord" / "main.py"),
        "-t",
        str(target),
        "--spec",
        str(TOPOLOGY),
    ]
    for spec in spec_files(sample, all_specs=all_specs):
        cmd.extend(["--spec", str(spec)])
    if skip_c2graph:
        cmd.append("--skip-c2graph")

    env = os.environ.copy()
    env["CONCORD_OUTPUT_DIR"] = str(out_dir)

    print(f"\n[MySQL] {sample['id']} -> {sample['module_target']}")
    print(f"  ref: {sample['buggy_ref']}")
    print(f"  family: {sample.get('family', '(none)')}")
    print(f"  output: {out_dir}")

    if dry_run:
        print(" ".join(cmd))
        return 0

    out_dir.mkdir(parents=True, exist_ok=True)
    checkout_ref(mysql_root, sample["buggy_ref"], dry_run=False)
    return subprocess.run(cmd, cwd=PROJECT_ROOT, env=env, check=False).returncode


def main() -> int:
    parser = argparse.ArgumentParser(description="Run module-level MySQL ConCord evaluation")
    parser.add_argument("--mysql-root", default=str(DEFAULT_MYSQL_ROOT), help="Path to mysql-server git checkout")
    parser.add_argument("--output", default="", help="Result directory name under experiments/evaluation/results")
    parser.add_argument("--sample", action="append", help="Run only the given sample id; repeatable")
    parser.add_argument("--limit", type=int, default=0, help="Run at most N manifest samples")
    parser.add_argument("--skip-c2graph", action="store_true", help="Reuse existing CPG from Gremlin")
    parser.add_argument("--all-specs", action="store_true", help="Run every MySQL spec family for each sample")
    parser.add_argument("--dry-run", action="store_true", help="Print commands without running checkout or ConCord")
    args = parser.parse_args()

    mysql_root = Path(args.mysql_root).resolve()
    manifest = load_manifest()
    samples = manifest.get("heldout_samples", manifest.get("primary_samples", []))
    if args.sample:
        wanted = set(args.sample)
        samples = [s for s in samples if s["id"] in wanted]
    if args.limit > 0:
        samples = samples[: args.limit]

    if not mysql_root.exists() and not args.dry_run:
        print(f"Error: MySQL checkout does not exist: {mysql_root}")
        return 2

    output_name = args.output or f"mysql_module_eval_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
    output_root = RESULTS_DIR / output_name

    failures = 0
    for sample in samples:
        rc = run_sample(sample, mysql_root, output_root, args.skip_c2graph, args.all_specs, args.dry_run)
        if rc != 0:
            failures += 1
            print(f"  x failed with exit code {rc}")

    print(f"\n[Done] samples={len(samples)} failures={failures} output={output_root}")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
