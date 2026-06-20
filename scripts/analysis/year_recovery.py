#!/usr/bin/env python3
"""Recover publish/fix years from raw bug-report metadata and patches."""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Dict, List, Optional, Tuple

BUG_REPORTS_DIR = Path("/home/ConCord/concurrency_bug_reports")

SOURCE_SUBDIR = {
    "syzbot": "syzbot",
    "mozilla_bugzilla": "mozilla",
    "mysql_github": "mysql_github",
}


def parse_year(value) -> Optional[int]:
    if value is None or value == "Unknown":
        return None
    match = re.search(r"(19|20)\d{2}", str(value))
    return int(match.group(0)) if match else None


def find_bug_dir(bug_id: str, source: str) -> Optional[Path]:
    subdir = SOURCE_SUBDIR.get(source, "")
    if subdir:
        candidate = BUG_REPORTS_DIR / subdir / bug_id
        if candidate.exists():
            return candidate
    for child in BUG_REPORTS_DIR.iterdir():
        if child.is_dir() and (child / bug_id).exists():
            return child / bug_id
    return None


def load_metadata(bug_dir: Path) -> Optional[Dict]:
    path = bug_dir / "metadata.json"
    if not path.exists():
        return None
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def primary_fix_commit(fix_commits: List[Dict]) -> Optional[Dict]:
    for commit in fix_commits:
        title = (commit.get("title") or "").strip()
        if title and title.lower() not in ("upstream", "") and not title.startswith("http"):
            return commit
    return fix_commits[0] if fix_commits else None


def year_from_syzbot_patch(bug_dir: Path, meta: Dict) -> Tuple[Optional[int], str]:
    patch_path = bug_dir / "patch.diff"
    if not patch_path.exists():
        return None, "no_patch"

    text = patch_path.read_text(encoding="utf-8", errors="replace")
    fix_commits = meta.get("syzbot_data", {}).get("fix_commits", [])
    commit = primary_fix_commit(fix_commits)
    if not commit:
        return None, "no_fix_commit"

    sha = commit.get("url", "").split("id=")[-1]
    lines = text.splitlines()
    if sha:
        for i, line in enumerate(lines):
            if line.startswith(f"From {sha}"):
                for j in range(i, min(i + 10, len(lines))):
                    if lines[j].startswith("Date:"):
                        year = parse_year(lines[j])
                        if year:
                            return year, "syzbot_fix_commit"
    return None, "syzbot_unmatched"


def recover_years(analysis: Dict) -> Dict:
    """
    Return resolved years and provenance.
    publish_year semantics:
      - Firefox: Bugzilla creation time
      - Linux (syzbot): primary fix commit year
      - MySQL: GitHub commit year
    """
    bug_id = analysis.get("bug_id", "")
    source = analysis.get("source", "Unknown")

    yaml_publish = parse_year(analysis.get("publish_year"))
    yaml_fix = parse_year(analysis.get("fix_year"))

    bug_dir = find_bug_dir(bug_id, source)
    meta = load_metadata(bug_dir) if bug_dir else None

    publish_year = yaml_publish
    fix_year = yaml_fix
    publish_source = "yaml.publish_year" if yaml_publish else None
    fix_source = "yaml.fix_year" if yaml_fix else None

    if meta:
        if source == "syzbot":
            recovered_fix, method = year_from_syzbot_patch(bug_dir, meta)
            if recovered_fix:
                fix_year = recovered_fix
                fix_source = method
                if publish_year is None:
                    publish_year = recovered_fix
                    publish_source = f"{method} (fix-year proxy)"
        else:
            published = meta.get("cve", {}).get("published")
            recovered_publish = parse_year(published)
            if recovered_publish:
                if publish_year is None:
                    publish_year = recovered_publish
                    publish_source = "metadata.cve.published"
                if fix_year is None:
                    fix_year = recovered_publish
                    fix_source = "metadata.cve.published"

    return {
        "publish_year": publish_year,
        "fix_year": fix_year,
        "publish_source": publish_source,
        "fix_source": fix_source,
    }
