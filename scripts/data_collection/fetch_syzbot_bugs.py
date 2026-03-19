#!/usr/bin/env python3
"""
Fetch concurrency-related bugs from Syzkaller/syzbot.

Syzbot is Google's automated kernel fuzzing system that continuously finds
and tracks Linux kernel bugs. This script fetches fixed bugs that are likely
concurrency-related (race conditions, deadlocks, UAF due to races, etc.).

The syzbot dashboard doesn't have a public API, so we parse the HTML pages
or use the exported JSON feeds where available.

Usage:
    python fetch_syzbot_bugs.py --output ./concurrency_bug_reports/syzbot --limit 500
"""

import argparse
import json
import os
import re
import sys
import time
from pathlib import Path
from typing import Dict, List, Optional, Any, Tuple
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

# Syzbot dashboard URLs
SYZBOT_BASE = "https://syzkaller.appspot.com"
SYZBOT_FIXED_URL = f"{SYZBOT_BASE}/upstream/fixed"
SYZBOT_OPEN_URL = f"{SYZBOT_BASE}/upstream"

# Keywords indicating concurrency bugs
# Strategy: broad collection, avoid lock-bias, cover multiple sync mechanisms
CONCURRENCY_KEYWORDS = [
    # General concurrency (high value, mechanism-neutral)
    "race",
    "KCSAN:",              # Kernel Concurrency Sanitizer - high precision
    "data-race",
    "concurrent",
    
    # Deadlock (specific category)
    "deadlock",
    "possible deadlock",
    "circular locking",
    
    # Wait/barrier/completion issues
    "WARNING: held lock freed",  # Often lifecycle/wait issues
    "suspicious RCU usage",      # RCU is a sync mechanism
    
    # Lifecycle/ordering issues (may involve async, callbacks)
    "use-after-free",            # Will need LLM filtering
    "KASAN: use-after-free",
    "KASAN: slab-use-after-free",
    
    # Context/scheduling issues
    "BUG: sleeping function called from invalid context",
    
    # Atomicity
    "WARNING: bad unlock balance",
    "WARNING: inconsistent lock state",
]

DEFAULT_OUTPUT = Path("concurrency_bug_reports/syzbot")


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
        help="Maximum number of bugs to fetch",
    )
    parser.add_argument(
        "--throttle",
        type=float,
        default=2.0,
        help="Delay between requests in seconds",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Only print bug info without saving",
    )
    parser.add_argument(
        "--include-open",
        action="store_true",
        help="Also include open (unfixed) bugs",
    )
    parser.add_argument(
        "--filter-concurrency",
        action="store_true",
        default=True,
        help="Only keep bugs that appear concurrency-related (default: True)",
    )
    parser.add_argument(
        "--no-filter",
        action="store_true",
        help="Disable concurrency filtering, fetch all bugs",
    )
    return parser.parse_args()


def is_concurrency_related(title: str, crash_type: str = "") -> bool:
    """
    Check if a bug title/type indicates a concurrency issue.
    """
    combined = f"{title} {crash_type}".lower()
    for keyword in CONCURRENCY_KEYWORDS:
        if keyword.lower() in combined:
            return True
    return False


def fetch_bug_list_page(
    session: requests.Session,
    url: str,
    throttle: float = 2.0,
) -> Tuple[List[Dict], Optional[str]]:
    """
    Fetch a page of bugs from syzbot dashboard.
    Returns (list of bugs, next_page_url or None).
    """
    bugs = []
    next_url = None
    
    try:
        resp = session.get(url, timeout=60)
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, "html.parser")
        
        # Find the bug table
        table = soup.find("table", class_="list_table")
        if not table:
            print(f"    Warning: No bug table found on {url}")
            return bugs, None
        
        rows = table.find_all("tr")
        for row in rows[1:]:  # Skip header
            cells = row.find_all("td")
            if len(cells) < 4:
                continue
            
            # Parse bug info from table row
            title_cell = cells[0]
            title_link = title_cell.find("a")
            if not title_link:
                continue
            
            bug_url = urljoin(SYZBOT_BASE, title_link.get("href", ""))
            title = title_link.get_text(strip=True)
            
            # Extract other columns (repro, bisect, count, last)
            repro = cells[1].get_text(strip=True) if len(cells) > 1 else ""
            bisect = cells[2].get_text(strip=True) if len(cells) > 2 else ""
            count = cells[3].get_text(strip=True) if len(cells) > 3 else ""
            last_time = cells[4].get_text(strip=True) if len(cells) > 4 else ""
            
            # Try to extract crash type from title
            crash_type = ""
            if ":" in title:
                crash_type = title.split(":")[0].strip()
            
            bugs.append({
                "title": title,
                "url": bug_url,
                "crash_type": crash_type,
                "repro": repro,
                "bisect": bisect,
                "count": count,
                "last_time": last_time,
            })
        
        # Check for next page link
        next_link = soup.find("a", string=re.compile(r"next|older", re.I))
        if next_link:
            next_url = urljoin(SYZBOT_BASE, next_link.get("href", ""))
        
        time.sleep(throttle)
        
    except requests.RequestException as e:
        print(f"    Error fetching {url}: {e}")
    
    return bugs, next_url


def fetch_bug_details(
    session: requests.Session,
    bug_url: str,
    throttle: float = 2.0,
) -> Dict[str, Any]:
    """
    Fetch detailed information from a bug's page.
    """
    details = {
        "crash_report": "",
        "fix_commits": [],
        "reproducer_c": None,
        "reproducer_syz": None,
        "kernel_config": None,
        "subsystem": "",
        "managers": [],
    }
    
    try:
        resp = session.get(bug_url, timeout=60)
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, "html.parser")
        
        # Find fix commits
        for link in soup.find_all("a", href=True):
            href = link.get("href", "")
            text = link.get_text(strip=True)
            
            # Git commit links
            if "git.kernel.org" in href or "github.com" in href:
                if "/commit/" in href or "?id=" in href:
                    details["fix_commits"].append({
                        "url": href,
                        "title": text,
                    })
        
        # Find reproducer links
        for link in soup.find_all("a", href=True):
            href = link.get("href", "")
            text = link.get_text(strip=True).lower()
            
            if "repro.c" in text or href.endswith(".c"):
                details["reproducer_c"] = urljoin(SYZBOT_BASE, href)
            elif "repro.syz" in text or "repro.prog" in text:
                details["reproducer_syz"] = urljoin(SYZBOT_BASE, href)
            elif "config" in text.lower() and href.endswith(".config"):
                details["kernel_config"] = urljoin(SYZBOT_BASE, href)
        
        # Find crash report (usually in a <pre> block)
        crash_pre = soup.find("pre", class_="crash_report")
        if crash_pre:
            details["crash_report"] = crash_pre.get_text()[:5000]  # Limit size
        
        # Try to find subsystem
        for span in soup.find_all("span"):
            text = span.get_text(strip=True)
            if text.startswith("Subsystem:"):
                details["subsystem"] = text.replace("Subsystem:", "").strip()
                break
        
        time.sleep(throttle)
        
    except requests.RequestException as e:
        print(f"    Error fetching details from {bug_url}: {e}")
    
    return details


def save_bug_report(
    bug: Dict,
    details: Dict,
    output_dir: Path,
) -> Path:
    """
    Save a syzbot bug report in pipeline-compatible format.
    """
    # Generate a unique ID from the URL
    bug_url = bug.get("url", "")
    bug_hash = bug_url.split("=")[-1] if "=" in bug_url else bug_url.split("/")[-1]
    bug_id = f"SYZBOT-{bug_hash[:16]}"
    
    bug_dir = output_dir / bug_id
    bug_dir.mkdir(parents=True, exist_ok=True)
    
    # Build references list
    references = [
        {"url": bug_url, "tags": ["issue-tracking"]},
    ]
    for commit in details.get("fix_commits", []):
        references.append({
            "url": commit.get("url", ""),
            "tags": ["patch"],
        })
    
    # Build metadata
    metadata = {
        "id": bug_id,
        "source": "syzbot",
        "syzbot_url": bug_url,
        "cve": {
            "id": bug_id,
            "descriptions": [
                {
                    "lang": "en",
                    "value": bug.get("title", ""),
                }
            ],
            "references": references,
        },
        "syzbot_data": {
            "title": bug.get("title"),
            "crash_type": bug.get("crash_type"),
            "repro_available": bug.get("repro", ""),
            "bisect_status": bug.get("bisect", ""),
            "crash_count": bug.get("count", ""),
            "last_occurrence": bug.get("last_time", ""),
            "subsystem": details.get("subsystem", ""),
            "fix_commits": details.get("fix_commits", []),
            "reproducer_c": details.get("reproducer_c"),
            "reproducer_syz": details.get("reproducer_syz"),
        },
    }
    
    # Save metadata
    metadata_path = bug_dir / "metadata.json"
    with open(metadata_path, "w", encoding="utf-8") as f:
        json.dump(metadata, f, indent=2, ensure_ascii=False)
    
    # Save summary
    summary_lines = [
        f"# {bug_id} - Syzbot Bug Report",
        "",
        "## Title",
        bug.get("title", "Unknown"),
        "",
        f"- **Crash Type**: {bug.get('crash_type', 'Unknown')}",
        f"- **Subsystem**: {details.get('subsystem', 'Unknown')}",
        f"- **Reproducer**: {bug.get('repro', 'N/A')}",
        f"- **Bisect**: {bug.get('bisect', 'N/A')}",
        f"- **Crash Count**: {bug.get('count', 'Unknown')}",
        "",
        "## References",
        f"- Syzbot: {bug_url}",
    ]
    
    for commit in details.get("fix_commits", []):
        summary_lines.append(f"- Fix: {commit.get('url', '')} ({commit.get('title', '')})")
    
    if details.get("reproducer_c"):
        summary_lines.append(f"- Reproducer (C): {details['reproducer_c']}")
    if details.get("reproducer_syz"):
        summary_lines.append(f"- Reproducer (syz): {details['reproducer_syz']}")
    
    summary_path = bug_dir / "summary.md"
    with open(summary_path, "w", encoding="utf-8") as f:
        f.write("\n".join(summary_lines))
    
    # Save crash report if available
    if details.get("crash_report"):
        crash_path = bug_dir / "crash_report.txt"
        with open(crash_path, "w", encoding="utf-8") as f:
            f.write(details["crash_report"])
    
    return bug_dir


def main():
    args = parse_args()
    
    output_dir = args.output.resolve()
    output_dir.mkdir(parents=True, exist_ok=True)
    
    session = requests.Session()
    session.headers.update({
        "User-Agent": "ConCord-Bug-Collector/1.0 (research project)",
        "Accept": "text/html,application/xhtml+xml",
    })
    
    print(f"[*] Fetching bugs from Syzbot...")
    print(f"[*] Output directory: {output_dir}")
    print(f"[*] Concurrency filter: {'disabled' if args.no_filter else 'enabled'}")
    print()
    
    # Collect bugs from fixed page(s)
    all_bugs = []
    urls_to_fetch = [SYZBOT_FIXED_URL]
    
    if args.include_open:
        urls_to_fetch.append(SYZBOT_OPEN_URL)
    
    for start_url in urls_to_fetch:
        print(f"[+] Fetching from {start_url}")
        current_url = start_url
        page_num = 1
        
        while current_url and len(all_bugs) < args.limit * 2:  # Fetch extra for filtering
            print(f"    Page {page_num}...")
            bugs, next_url = fetch_bug_list_page(session, current_url, throttle=args.throttle)
            
            for bug in bugs:
                # Apply concurrency filter unless disabled
                if args.no_filter or is_concurrency_related(bug["title"], bug.get("crash_type", "")):
                    all_bugs.append(bug)
            
            print(f"    Found {len(bugs)} bugs, {len(all_bugs)} concurrency-related so far")
            
            if len(all_bugs) >= args.limit:
                break
            
            current_url = next_url
            page_num += 1
    
    # Limit to requested number
    all_bugs = all_bugs[:args.limit]
    
    print()
    print(f"[*] Total concurrency-related bugs: {len(all_bugs)}")
    
    if args.dry_run:
        print("\n[Dry run] Bug titles:")
        for bug in all_bugs[:50]:
            print(f"  - {bug['title'][:80]}")
        if len(all_bugs) > 50:
            print(f"  ... and {len(all_bugs) - 50} more")
        return
    
    print()
    print("[*] Fetching details and saving bug reports...")
    
    saved_count = 0
    for i, bug in enumerate(all_bugs):
        print(f"    [{i+1}/{len(all_bugs)}] {bug['title'][:60]}...")
        
        details = fetch_bug_details(session, bug["url"], throttle=args.throttle)
        save_bug_report(bug, details, output_dir)
        saved_count += 1
        
        if saved_count % 20 == 0:
            print(f"    Progress: {saved_count}/{len(all_bugs)}")
    
    print()
    print(f"[✓] Done! Saved {saved_count} bugs to {output_dir}")


if __name__ == "__main__":
    main()
