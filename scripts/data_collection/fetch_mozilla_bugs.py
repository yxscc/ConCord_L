#!/usr/bin/env python3
"""
Fetch concurrency-related bugs from Mozilla Bugzilla using REST API.

This script searches for bugs with keywords like "race-condition", "thread-safety",
"deadlock" in Firefox/Core products and saves them in a format compatible with
the existing concurrency_cve_reports pipeline.

Usage:
    python fetch_mozilla_bugs.py --output ./concurrency_bug_reports/mozilla --limit 200
"""

import argparse
import json
import os
import sys
import time
from pathlib import Path
from typing import Dict, List, Optional, Any

import requests

# Mozilla Bugzilla REST API endpoint
BUGZILLA_API = "https://bugzilla.mozilla.org/rest/bug"

# Concurrency-related search configurations
# Use Bugzilla native REST API params: keywords (official), summary (text search)
# See: https://wiki.mozilla.org/Bugzilla:BzAPI:Search
SEARCH_CONFIGS = [
    # Official Mozilla keywords (exact match)
    {"keywords": "race-condition", "resolution": "FIXED"},
    {"keywords": "thread-safety", "resolution": "FIXED"},
    {"keywords": "deadlock", "resolution": "FIXED"},
    # Summary text search (contains_all_words)
    {"summary": "race condition", "summary_type": "contains_all_words", "resolution": "FIXED"},
    {"summary": "data race", "summary_type": "contains_all_words", "resolution": "FIXED"},
    {"summary": "deadlock", "summary_type": "contains_all_words", "resolution": "FIXED"},
    {"summary": "concurrent access", "summary_type": "contains_all_words", "resolution": "FIXED"},
]

# Products to focus on (Firefox-related)
TARGET_PRODUCTS = [
    "Core",
    "Firefox",
    "Toolkit",
]

DEFAULT_OUTPUT = Path("concurrency_bug_reports/mozilla")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT,
        help="Output directory for bug reports",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=500,
        help="Maximum number of bugs to fetch per search query",
    )
    parser.add_argument(
        "--throttle",
        type=float,
        default=1.0,
        help="Delay between API requests in seconds",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Only print bug IDs without saving",
    )
    parser.add_argument(
        "--include-comments",
        action="store_true",
        help="Fetch comments for each bug (slower)",
    )
    parser.add_argument(
        "--products",
        type=str,
        default=None,
        help="Comma-separated list of products to search (default: Core,Firefox,Toolkit)",
    )
    parser.add_argument(
        "--max-total",
        type=int,
        default=500,
        help="Stop after collecting this many unique bugs (default: 500)",
    )
    return parser.parse_args()


def search_bugs(
    session: requests.Session,
    params: Dict[str, Any],
    limit: int = 500,
    throttle: float = 1.0,
) -> List[Dict]:
    """
    Search for bugs using the Bugzilla REST API.
    """
    all_bugs = []
    offset = 0
    page_size = min(limit, 500)  # Bugzilla max is typically 500
    
    while True:
        query_params = {
            **params,
            "limit": page_size,
            "offset": offset,
            "include_fields": "id,summary,status,resolution,product,component,"
                              "creation_time,last_change_time,keywords,severity,"
                              "priority,cf_crash_signature,whiteboard,url,see_also",
        }
        
        try:
            resp = session.get(BUGZILLA_API, params=query_params, timeout=60)
            resp.raise_for_status()
            data = resp.json()
            if "error" in data:
                print(f"    API error: {data.get('message', data['error'])}")
                break
            bugs = data.get("bugs", [])
            
            if not bugs:
                break
                
            all_bugs.extend(bugs)
            print(f"    Fetched {len(bugs)} bugs (total: {len(all_bugs)})")
            
            if len(bugs) < page_size or len(all_bugs) >= limit:
                break
                
            offset += page_size
            time.sleep(throttle)
            
        except requests.RequestException as e:
            print(f"    Error fetching bugs: {e}")
            break
    
    return all_bugs[:limit]


def fetch_bug_comments(
    session: requests.Session,
    bug_id: int,
    throttle: float = 0.5,
) -> List[Dict]:
    """
    Fetch comments for a specific bug.
    """
    url = f"{BUGZILLA_API}/{bug_id}/comment"
    try:
        resp = session.get(url, timeout=30)
        resp.raise_for_status()
        data = resp.json()
        comments = data.get("bugs", {}).get(str(bug_id), {}).get("comments", [])
        time.sleep(throttle)
        return comments
    except requests.RequestException as e:
        print(f"    Error fetching comments for bug {bug_id}: {e}")
        return []


def fetch_bug_attachments(
    session: requests.Session,
    bug_id: int,
    throttle: float = 0.5,
) -> List[Dict]:
    """
    Fetch attachment metadata for a specific bug (not the actual data).
    """
    url = f"{BUGZILLA_API}/{bug_id}/attachment"
    params = {"include_fields": "id,summary,file_name,content_type,is_patch,creation_time"}
    try:
        resp = session.get(url, params=params, timeout=30)
        resp.raise_for_status()
        data = resp.json()
        attachments = data.get("bugs", {}).get(str(bug_id), [])
        time.sleep(throttle)
        return attachments
    except requests.RequestException as e:
        print(f"    Error fetching attachments for bug {bug_id}: {e}")
        return []


def save_bug_report(
    bug: Dict,
    output_dir: Path,
    comments: Optional[List[Dict]] = None,
    attachments: Optional[List[Dict]] = None,
) -> Path:
    """
    Save a bug report in a format compatible with the existing pipeline.
    """
    bug_id = bug["id"]
    bug_dir = output_dir / f"MOZILLA-{bug_id}"
    bug_dir.mkdir(parents=True, exist_ok=True)
    
    # Build metadata in CVE-compatible format
    metadata = {
        "id": f"MOZILLA-{bug_id}",
        "source": "mozilla_bugzilla",
        "bugzilla_id": bug_id,
        "cve": {
            "id": f"MOZILLA-{bug_id}",
            "published": bug.get("creation_time"),
            "lastModified": bug.get("last_change_time"),
            "descriptions": [
                {
                    "lang": "en",
                    "value": bug.get("summary", ""),
                }
            ],
            "references": [
                {
                    "url": f"https://bugzilla.mozilla.org/show_bug.cgi?id={bug_id}",
                    "tags": ["issue-tracking"],
                }
            ],
        },
        "bugzilla_data": {
            "id": bug_id,
            "summary": bug.get("summary"),
            "status": bug.get("status"),
            "resolution": bug.get("resolution"),
            "product": bug.get("product"),
            "component": bug.get("component"),
            "keywords": bug.get("keywords", []),
            "severity": bug.get("severity"),
            "priority": bug.get("priority"),
            "whiteboard": bug.get("whiteboard"),
            "see_also": bug.get("see_also", []),
            "url": bug.get("url"),
            "cf_crash_signature": bug.get("cf_crash_signature"),
        },
    }
    
    # Add see_also links as references
    for link in bug.get("see_also", []):
        if "github.com" in link and "/commit/" in link:
            metadata["cve"]["references"].append({
                "url": link,
                "tags": ["patch"],
            })
        else:
            metadata["cve"]["references"].append({
                "url": link,
                "tags": ["related"],
            })
    
    # Save metadata
    metadata_path = bug_dir / "metadata.json"
    with open(metadata_path, "w", encoding="utf-8") as f:
        json.dump(metadata, f, indent=2, ensure_ascii=False)
    
    # Save summary
    summary_lines = [
        f"# MOZILLA-{bug_id} Bug Report",
        "",
        "## Summary",
        bug.get("summary", "No summary"),
        "",
        f"- **Product**: {bug.get('product')}",
        f"- **Component**: {bug.get('component')}",
        f"- **Status**: {bug.get('status')} ({bug.get('resolution')})",
        f"- **Keywords**: {', '.join(bug.get('keywords', []))}",
        f"- **Severity**: {bug.get('severity')}",
        f"- **Created**: {bug.get('creation_time')}",
        "",
        "## References",
        f"- https://bugzilla.mozilla.org/show_bug.cgi?id={bug_id}",
    ]
    
    for link in bug.get("see_also", []):
        summary_lines.append(f"- {link}")
    
    summary_path = bug_dir / "summary.md"
    with open(summary_path, "w", encoding="utf-8") as f:
        f.write("\n".join(summary_lines))
    
    # Save comments if provided
    if comments:
        comments_path = bug_dir / "comments.json"
        with open(comments_path, "w", encoding="utf-8") as f:
            json.dump(comments, f, indent=2, ensure_ascii=False)
        
        # Also save as markdown for readability
        comments_md_lines = [f"# Comments for MOZILLA-{bug_id}", ""]
        for i, comment in enumerate(comments):
            comments_md_lines.append(f"## Comment {i} by {comment.get('author', 'unknown')}")
            comments_md_lines.append(f"*{comment.get('creation_time', '')}*")
            comments_md_lines.append("")
            comments_md_lines.append(comment.get("text", ""))
            comments_md_lines.append("")
            comments_md_lines.append("---")
            comments_md_lines.append("")
        
        comments_md_path = bug_dir / "comments.md"
        with open(comments_md_path, "w", encoding="utf-8") as f:
            f.write("\n".join(comments_md_lines))
    
    # Save attachments metadata if provided
    if attachments:
        attachments_path = bug_dir / "attachments.json"
        with open(attachments_path, "w", encoding="utf-8") as f:
            json.dump(attachments, f, indent=2, ensure_ascii=False)
    
    return bug_dir


def main():
    args = parse_args()
    
    output_dir = args.output.resolve()
    output_dir.mkdir(parents=True, exist_ok=True)
    
    products = TARGET_PRODUCTS
    if args.products:
        products = [p.strip() for p in args.products.split(",")]
    
    session = requests.Session()
    session.headers.update({
        "User-Agent": "ConCord-Bug-Collector/1.0",
        "Accept": "application/json",
    })
    
    all_bugs: Dict[int, Dict] = {}
    
    print(f"[*] Searching Mozilla Bugzilla for concurrency bugs...")
    print(f"[*] Products: {', '.join(products)}")
    print(f"[*] Output directory: {output_dir}")
    print()
    
    for config in SEARCH_CONFIGS:
        if len(all_bugs) >= args.max_total:
            break
        for product in products:
            if len(all_bugs) >= args.max_total:
                break
            params = {**config, "product": product}
            query_desc = " ".join(f"{k}={v}" for k, v in params.items())
            print(f"[+] Query: {query_desc}")
            
            bugs = search_bugs(
                session, params,
                limit=min(args.limit, args.max_total - len(all_bugs) + 50),
                throttle=args.throttle,
            )
            
            for bug in bugs:
                bug_id = bug["id"]
                if bug_id not in all_bugs:
                    all_bugs[bug_id] = bug
            
            print(f"    Unique bugs so far: {len(all_bugs)}")
            time.sleep(args.throttle)
    
    print()
    print(f"[*] Total unique bugs found: {len(all_bugs)}")
    
    if args.dry_run:
        print("\n[Dry run] Bug IDs:")
        for bug_id in sorted(all_bugs.keys()):
            bug = all_bugs[bug_id]
            print(f"  MOZILLA-{bug_id}: {bug.get('summary', '')[:80]}")
        return
    
    print()
    print("[*] Saving bug reports...")
    
    saved_count = 0
    for bug_id, bug in sorted(all_bugs.items()):
        comments = None
        attachments = None
        
        if args.include_comments:
            comments = fetch_bug_comments(session, bug_id, throttle=args.throttle)
            attachments = fetch_bug_attachments(session, bug_id, throttle=args.throttle)
        
        bug_dir = save_bug_report(bug, output_dir, comments, attachments)
        saved_count += 1
        
        if saved_count % 50 == 0:
            print(f"    Saved {saved_count}/{len(all_bugs)} bugs...")
    
    print()
    print(f"[✓] Done! Saved {saved_count} bugs to {output_dir}")


if __name__ == "__main__":
    main()
