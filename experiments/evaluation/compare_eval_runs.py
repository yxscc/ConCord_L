#!/usr/bin/env python3
"""
Compare two ConGQL evaluation result directories.

This is a reporting helper for pattern-optimization loops. It compares summary
and recall triage outputs when available; it does not participate in detection.
"""

from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path
from typing import Any


def read_json(path: Path) -> Any:
    if not path.exists():
        return None
    return json.loads(path.read_text())


def module_dir(module: str) -> str:
    return module.replace("/", "_")


def load_summary(run: Path) -> dict[str, Any]:
    summary = read_json(run / "summary.json")
    if summary:
        return summary

    results = []
    for report_path in sorted(run.glob("*/report.json")):
        report = read_json(report_path) or {}
        module = report_path.parent.name
        results.append(
            {
                "module": module,
                "total_findings": report.get("total", 0),
                "findings_by_pattern": Counter(
                    b.get("pattern", "unknown") for b in report.get("bugs", [])
                ),
            }
        )
    return {"results": results, "total_findings": sum(r["total_findings"] for r in results)}


def load_triage(run: Path) -> dict[tuple[str, str], dict[str, Any]]:
    triage = read_json(run / "recall_candidate_analysis.json")
    if not triage:
        return {}
    out: dict[tuple[str, str], dict[str, Any]] = {}
    for module, mod in triage.get("modules", {}).items():
        for row in mod.get("bugs", []):
            bug = row["bug"]["bug_id"]
            out[(module, bug)] = row
    return out


def pattern_counts(run: Path, module: str) -> Counter[str]:
    report = read_json(run / module_dir(module) / "report.json")
    if not report:
        # Some focused scripts use already-normalized directory names.
        report = read_json(run / module / "report.json")
    if not report:
        return Counter()
    return Counter(b.get("pattern", "unknown") for b in report.get("bugs", []))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("base", type=Path)
    ap.add_argument("new", type=Path)
    ap.add_argument("--output", type=Path)
    args = ap.parse_args()

    base_summary = load_summary(args.base)
    new_summary = load_summary(args.new)
    base_results = {r["module"]: r for r in base_summary.get("results", [])}
    new_results = {r["module"]: r for r in new_summary.get("results", [])}
    modules = sorted(set(base_results) | set(new_results))

    lines = [
        "# Evaluation Run Comparison",
        "",
        f"Base: `{args.base}`",
        f"New: `{args.new}`",
        "",
        "## Findings By Module",
        "",
        "| Module | Base | New | Delta |",
        "| --- | ---: | ---: | ---: |",
    ]
    for module in modules:
        b = base_results.get(module, {}).get("total_findings", 0)
        n = new_results.get(module, {}).get("total_findings", 0)
        lines.append(f"| `{module}` | {b} | {n} | {n - b:+d} |")

    lines.extend(["", "## Pattern Deltas", ""])
    for module in modules:
        bc = pattern_counts(args.base, module)
        nc = pattern_counts(args.new, module)
        delta = {p: nc.get(p, 0) - bc.get(p, 0) for p in set(bc) | set(nc)}
        changed = {p: d for p, d in delta.items() if d}
        if not changed:
            continue
        lines.append(f"### `{module}`")
        for pattern, d in sorted(changed.items(), key=lambda kv: (-abs(kv[1]), kv[0])):
            lines.append(f"- `{pattern}`: {bc.get(pattern, 0)} -> {nc.get(pattern, 0)} ({d:+d})")
        lines.append("")

    base_triage = load_triage(args.base)
    new_triage = load_triage(args.new)
    if base_triage or new_triage:
        lines.extend(["## Strong Candidate Changes", ""])
        keys = sorted(set(base_triage) | set(new_triage))
        for key in keys:
            b = base_triage.get(key, {})
            n = new_triage.get(key, {})
            bs = b.get("strong_candidate_count", 0)
            ns = n.get("strong_candidate_count", 0)
            if bs == ns:
                continue
            module, bug = key
            title = (n.get("bug") or b.get("bug") or {}).get("title", "")
            lines.append(f"- `{module}` `{bug}`: strong {bs} -> {ns}. {title}")

    text = "\n".join(lines) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(text)
        print(f"Wrote {args.output}")
    else:
        print(text)


if __name__ == "__main__":
    main()
