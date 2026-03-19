#!/usr/bin/env python3
"""
Fetch patches for Mozilla bugs via Bugzilla REST API attachment endpoint.
Also tries hg.mozilla.org raw-rev as fallback from comments.
"""

import json
import re
import os
import sys
import time
import base64
import argparse
import requests
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed
from tqdm import tqdm
from typing import List, Dict, Optional, Tuple
import logging

logging.basicConfig(
    level=logging.INFO,
    format='[%(asctime)s] [%(levelname)s] %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)
log = logging.getLogger(__name__)

HG_MOZILLA_PATTERN = re.compile(
    r'https?://hg\.mozilla\.org/([^/\s]+(?:/[^/\s]+)?)/rev/([0-9a-f]{12,40})',
    re.IGNORECASE
)


def fetch_patches_via_bugzilla_api(bugzilla_id: int, session: requests.Session) -> List[Dict]:
    """Fetch patch attachments via Bugzilla REST API"""
    url = f"https://bugzilla.mozilla.org/rest/bug/{bugzilla_id}/attachment"
    params = {"include_fields": "id,file_name,content_type,is_patch,data,summary,creation_time"}
    
    try:
        resp = session.get(url, params=params, timeout=30)
        if resp.status_code != 200:
            return []
        
        data = resp.json()
        patches = []
        for att in data.get("bugs", {}).get(str(bugzilla_id), []):
            if not att.get("is_patch"):
                continue
            raw = att.get("data", "")
            if not raw:
                continue
            try:
                content = base64.b64decode(raw).decode("utf-8", errors="replace")
            except Exception:
                continue
            patches.append({
                "id": att["id"],
                "file_name": att.get("file_name", ""),
                "summary": att.get("summary", ""),
                "creation_time": att.get("creation_time", ""),
                "content": content,
            })
        return patches
    except Exception as e:
        log.debug(f"API error for bug {bugzilla_id}: {e}")
        return []


def extract_hg_urls_from_comments(comments_path: Path) -> List[Tuple[str, str]]:
    """Extract (repo, rev) tuples from comments.json"""
    results = []
    try:
        with open(comments_path) as f:
            comments = json.load(f)
        for comment in comments:
            text = comment.get("text", "") or comment.get("raw_text", "")
            for match in HG_MOZILLA_PATTERN.finditer(text):
                results.append((match.group(1), match.group(2)))
    except Exception:
        pass
    
    seen = set()
    deduped = []
    for repo, rev in results:
        if "mozilla-central" in repo:
            key = rev
        else:
            key = (repo, rev)
        if key not in seen:
            seen.add(key)
            deduped.append((repo, rev))
    return deduped


def fetch_hg_raw_diff(repo: str, rev: str, session: requests.Session) -> Optional[str]:
    """Fetch raw diff from hg.mozilla.org"""
    url = f"https://hg.mozilla.org/{repo}/raw-rev/{rev}"
    try:
        resp = session.get(url, timeout=30)
        if resp.status_code == 200 and not resp.text.strip().startswith("<!DOCTYPE"):
            return resp.text
    except Exception:
        pass
    return None


def process_bug_dir(bug_dir: Path, session: requests.Session, overwrite: bool = False) -> Dict:
    """Process a single Mozilla bug directory"""
    result = {
        "id": bug_dir.name,
        "method": None,
        "patch_saved": False,
        "error": None,
    }
    
    patch_path = bug_dir / "patch.diff"
    metadata_path = bug_dir / "metadata.json"
    comments_path = bug_dir / "comments.json"
    
    if patch_path.exists() and not overwrite:
        existing = patch_path.read_text(errors="replace")[:100]
        if "<!DOCTYPE" not in existing:
            result["patch_saved"] = True
            result["method"] = "existing"
            return result

    bugzilla_id = None
    if metadata_path.exists():
        try:
            with open(metadata_path) as f:
                meta = json.load(f)
            bugzilla_id = meta.get("bugzilla_data", {}).get("id") or meta.get("bugzilla_id")
        except Exception:
            pass

    # Method 1: Bugzilla attachment API
    if bugzilla_id:
        patches = fetch_patches_via_bugzilla_api(bugzilla_id, session)
        if patches:
            combined = []
            for p in patches:
                header = f"# --- Patch attachment: {p['file_name']} (id={p['id']}) ---\n"
                combined.append(header + p["content"])
            with open(patch_path, "w") as f:
                f.write("\n\n".join(combined))
            result["patch_saved"] = True
            result["method"] = "bugzilla_api"
            return result

    # Method 2: hg.mozilla.org from comments
    if comments_path.exists():
        hg_urls = extract_hg_urls_from_comments(comments_path)
        all_diffs = []
        for repo, rev in hg_urls[:5]:
            diff = fetch_hg_raw_diff(repo, rev, session)
            if diff:
                header = f"\n# --- Patch from: https://hg.mozilla.org/{repo}/rev/{rev} ---\n\n"
                all_diffs.append(header + diff)
        if all_diffs:
            with open(patch_path, "w") as f:
                f.write("\n".join(all_diffs))
            result["patch_saved"] = True
            result["method"] = "hg_raw_rev"
            return result

    result["error"] = "No patches found"
    return result


def main():
    parser = argparse.ArgumentParser(description="Fetch Mozilla patches via Bugzilla API + hg fallback")
    parser.add_argument("--input-dir", default="./concurrency_bug_reports/mozilla")
    parser.add_argument("--workers", type=int, default=3)
    parser.add_argument("--overwrite", action="store_true")
    args = parser.parse_args()

    input_dir = Path(args.input_dir)
    if not input_dir.exists():
        print(f"[ERROR] Directory not found: {input_dir}")
        sys.exit(1)

    bug_dirs = sorted([d for d in input_dir.iterdir() if d.is_dir()])
    log.info(f"Found {len(bug_dirs)} Mozilla bug directories")

    session = requests.Session()
    session.headers.update({"User-Agent": "Mozilla/5.0 (compatible; research bot)"})

    stats = {"total": 0, "bugzilla_api": 0, "hg_raw_rev": 0, "existing": 0, "failed": 0}

    with ThreadPoolExecutor(max_workers=args.workers) as executor:
        futures = {executor.submit(process_bug_dir, d, session, args.overwrite): d for d in bug_dirs}
        for future in tqdm(as_completed(futures), total=len(futures), desc="Processing"):
            r = future.result()
            stats["total"] += 1
            if r["patch_saved"]:
                method = r.get("method", "unknown")
                stats[method] = stats.get(method, 0) + 1
            else:
                stats["failed"] += 1

    log.info("Results:")
    log.info(f"  Total: {stats['total']}")
    log.info(f"  Via Bugzilla API: {stats['bugzilla_api']}")
    log.info(f"  Via hg raw-rev: {stats['hg_raw_rev']}")
    log.info(f"  Already existed: {stats['existing']}")
    log.info(f"  Failed: {stats['failed']}")
    log.info(f"  Total with patches: {stats['bugzilla_api'] + stats['hg_raw_rev'] + stats['existing']}")


if __name__ == "__main__":
    main()
