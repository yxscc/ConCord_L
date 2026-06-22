#!/usr/bin/env python3
"""Export lightweight metadata for the paper 8-module evaluation bug set."""

from __future__ import annotations

import json
import re
import shutil
from pathlib import Path
from typing import Any, Dict, List, Optional

ROOT = Path(__file__).resolve().parents[2]
CONFIG = ROOT / "experiments/evaluation/configs/paper_8module_bug_set.json"
ELIGIBLE_CONFIG = ROOT / "experiments/evaluation/configs/paper_8module_eligible_config.json"
REPORTS = ROOT / "concurrency_bug_reports/syzbot"
OUT = ROOT / "dataset/paper_8module"


def primary_fix_commit(fix_commits: List[Dict[str, Any]]) -> Optional[Dict[str, Any]]:
    for commit in fix_commits:
        title = (commit.get("title") or "").strip()
        if title and title.lower() not in ("upstream", "") and not title.startswith("http"):
            return commit
    return fix_commits[0] if fix_commits else None


def slim_metadata(meta: Dict[str, Any]) -> Dict[str, Any]:
    syz = meta.get("syzbot_data", {})
    fix_commits = syz.get("fix_commits", [])
    primary = primary_fix_commit(fix_commits)
    refs = meta.get("cve", {}).get("references", [])
    patch_refs = [r for r in refs if "patch" in (r.get("tags") or [])][:8]

    return {
        "id": meta.get("id"),
        "source": meta.get("source", "syzbot"),
        "syzbot_url": meta.get("syzbot_url"),
        "title": syz.get("title") or meta.get("cve", {}).get("descriptions", [{}])[0].get("value"),
        "crash_type": syz.get("crash_type"),
        "subsystem": syz.get("subsystem"),
        "repro_available": syz.get("repro_available"),
        "bisect_status": syz.get("bisect_status"),
        "primary_fix_commit": primary,
        "fix_commits": fix_commits[:6],
        "references": patch_refs,
    }


def build_manifest(bug_set: Dict[str, Any]) -> List[Dict[str, Any]]:
    rows: List[Dict[str, Any]] = []
    for module_entry in bug_set["modules"]:
        module = module_entry["module"]
        version = module_entry.get("version")
        version_date = module_entry.get("version_date")
        for bug_id in module_entry.get("eligible_bug_ids", []):
            meta_path = REPORTS / bug_id / "metadata.json"
            row: Dict[str, Any] = {
                "bug_id": bug_id,
                "module": module,
                "kernel_version": version,
                "version_date": version_date,
                "eligible": True,
            }
            if meta_path.exists():
                meta = json.loads(meta_path.read_text(encoding="utf-8"))
                slim = slim_metadata(meta)
                row.update(
                    {
                        "title": slim.get("title"),
                        "crash_type": slim.get("crash_type"),
                        "syzbot_url": slim.get("syzbot_url"),
                        "primary_fix_commit": slim.get("primary_fix_commit"),
                    }
                )
            rows.append(row)

        for bug_id in module_entry.get("excluded_bug_ids", []):
            rows.append(
                {
                    "bug_id": bug_id,
                    "module": module,
                    "kernel_version": version,
                    "version_date": version_date,
                    "eligible": False,
                }
            )
    return rows


def main() -> None:
    if not CONFIG.exists():
        raise SystemExit(f"Missing config: {CONFIG}")

    bug_set = json.loads(CONFIG.read_text(encoding="utf-8"))
    OUT.mkdir(parents=True, exist_ok=True)
    meta_dir = OUT / "metadata"
    meta_dir.mkdir(exist_ok=True)

    shutil.copy2(CONFIG, OUT / "bug_set.json")
    if ELIGIBLE_CONFIG.exists():
        shutil.copy2(ELIGIBLE_CONFIG, OUT / "eligible_config.json")

    eligible_ids: List[str] = []
    for module_entry in bug_set["modules"]:
        eligible_ids.extend(module_entry.get("eligible_bug_ids", []))

    copied = 0
    for bug_id in eligible_ids:
        src = REPORTS / bug_id / "metadata.json"
        if not src.exists():
            raise SystemExit(f"Missing metadata for eligible bug: {bug_id}")
        full = json.loads(src.read_text(encoding="utf-8"))
        slim = slim_metadata(full)
        (meta_dir / f"{bug_id}.json").write_text(
            json.dumps(slim, indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )
        copied += 1

    manifest = build_manifest(bug_set)
    (OUT / "manifest.json").write_text(
        json.dumps(
            {
                "name": "paper_8module_eval_metadata",
                "eligible_bug_count": len(eligible_ids),
                "paper_table_bug_count": 64,
                "note": (
                    "Repository artifacts recover 63 eligible bugs across 8 modules. "
                    "The paper table reports 64 total bugs; see bug_set.json provenance."
                ),
                "bugs": manifest,
            },
            indent=2,
            ensure_ascii=False,
        )
        + "\n",
        encoding="utf-8",
    )

    print(f"Exported {copied} metadata files to {meta_dir}")
    print(f"Wrote manifest with {len(manifest)} rows to {OUT / 'manifest.json'}")


if __name__ == "__main__":
    main()
