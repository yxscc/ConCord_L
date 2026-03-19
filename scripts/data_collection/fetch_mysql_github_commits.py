#!/usr/bin/env python3
"""
Fetch concurrency-related commits from MySQL GitHub repository.

Since bugs.mysql.com blocks automated access, this script uses GitHub's
commit search API to find concurrency-related fixes in the MySQL server
repository.

Usage:
    python fetch_mysql_github_commits.py --output ./concurrency_bug_reports/mysql_github --limit 200
"""

import argparse
import json
import os
import re
import time
from pathlib import Path
from typing import Dict, List, Optional, Any

import requests

# GitHub API endpoints
GITHUB_API = "https://api.github.com"
GITHUB_SEARCH_COMMITS = f"{GITHUB_API}/search/commits"

# MySQL repositories to search
MYSQL_REPOS = [
    "mysql/mysql-server",
]

# Search queries for concurrency bugs
SEARCH_QUERIES = [
    "race condition",
    "data race",
    "deadlock",
    "thread safety",
    "concurrent access",
    "atomicity",
    "synchronization fix",
    "lock order",
    "mutex",
]

DEFAULT_OUTPUT = Path("concurrency_bug_reports/mysql_github")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT,
        help="Output directory for commit reports",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=200,
        help="Maximum number of commits to fetch",
    )
    parser.add_argument(
        "--throttle",
        type=float,
        default=2.0,
        help="Delay between API requests in seconds (GitHub rate limiting)",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Only print commit info without saving",
    )
    parser.add_argument(
        "--token",
        type=str,
        default=os.environ.get("GITHUB_TOKEN"),
        help="GitHub personal access token (optional, increases rate limit)",
    )
    return parser.parse_args()


def search_commits(
    session: requests.Session,
    repo: str,
    query: str,
    limit: int = 100,
    throttle: float = 2.0,
) -> List[Dict]:
    """
    Search for commits matching a query in a repository.
    """
    commits = []
    page = 1
    per_page = min(limit, 100)  # GitHub max is 100
    
    while len(commits) < limit:
        params = {
            "q": f"repo:{repo} {query}",
            "per_page": per_page,
            "page": page,
        }
        
        try:
            resp = session.get(
                GITHUB_SEARCH_COMMITS,
                params=params,
                timeout=30,
            )
            
            if resp.status_code == 403:
                print(f"    Rate limited, waiting 60s...")
                time.sleep(60)
                continue
            
            resp.raise_for_status()
            data = resp.json()
            
            items = data.get("items", [])
            if not items:
                break
            
            for item in items:
                commit_data = {
                    "sha": item.get("sha"),
                    "message": item.get("commit", {}).get("message", ""),
                    "author": item.get("commit", {}).get("author", {}).get("name", ""),
                    "date": item.get("commit", {}).get("author", {}).get("date", ""),
                    "url": item.get("html_url", ""),
                    "repo": repo,
                    "search_query": query,
                }
                commits.append(commit_data)
            
            if len(items) < per_page or len(commits) >= limit:
                break
            
            page += 1
            time.sleep(throttle)
            
        except requests.RequestException as e:
            print(f"    Error searching commits: {e}")
            break
    
    return commits[:limit]


def fetch_commit_patch(
    session: requests.Session,
    repo: str,
    sha: str,
    throttle: float = 1.0,
) -> Optional[str]:
    """
    Fetch the patch content for a specific commit.
    """
    url = f"{GITHUB_API}/repos/{repo}/commits/{sha}"
    
    try:
        resp = session.get(
            url,
            headers={"Accept": "application/vnd.github.v3.patch"},
            timeout=30,
        )
        
        if resp.status_code == 200:
            time.sleep(throttle)
            return resp.text
        
    except requests.RequestException as e:
        print(f"    Error fetching patch for {sha[:8]}: {e}")
    
    return None


def save_commit_report(
    commit: Dict,
    patch: Optional[str],
    output_dir: Path,
) -> Path:
    """
    Save a commit report in pipeline-compatible format.
    """
    sha = commit["sha"]
    short_sha = sha[:12]
    report_id = f"MYSQL-GH-{short_sha}"
    
    commit_dir = output_dir / report_id
    commit_dir.mkdir(parents=True, exist_ok=True)
    
    # Extract bug ID from commit message if present
    bug_match = re.search(r"Bug#(\d+)", commit["message"])
    bug_id = bug_match.group(1) if bug_match else None
    
    # Build metadata
    metadata = {
        "id": report_id,
        "source": "mysql_github",
        "github_sha": sha,
        "mysql_bug_id": bug_id,
        "cve": {
            "id": report_id,
            "published": commit.get("date"),
            "descriptions": [
                {
                    "lang": "en",
                    "value": commit.get("message", "")[:2000],
                }
            ],
            "references": [
                {
                    "url": commit.get("url", ""),
                    "tags": ["patch"],
                }
            ],
        },
        "github_data": {
            "sha": sha,
            "repo": commit.get("repo"),
            "author": commit.get("author"),
            "date": commit.get("date"),
            "message": commit.get("message"),
            "search_query": commit.get("search_query"),
        },
    }
    
    # Add MySQL bug tracker reference if bug ID found
    if bug_id:
        metadata["cve"]["references"].append({
            "url": f"https://bugs.mysql.com/bug.php?id={bug_id}",
            "tags": ["issue-tracking"],
        })
    
    # Save metadata
    metadata_path = commit_dir / "metadata.json"
    with open(metadata_path, "w", encoding="utf-8") as f:
        json.dump(metadata, f, indent=2, ensure_ascii=False)
    
    # Save summary
    message_lines = commit["message"].split("\n")
    title = message_lines[0][:100] if message_lines else "Unknown"
    
    summary_lines = [
        f"# {report_id} - MySQL GitHub Commit",
        "",
        "## Title",
        title,
        "",
        f"- **SHA**: `{sha}`",
        f"- **Author**: {commit.get('author', 'Unknown')}",
        f"- **Date**: {commit.get('date', 'Unknown')}",
        f"- **Bug ID**: {bug_id or 'N/A'}",
        f"- **Search Query**: {commit.get('search_query', '')}",
        "",
        "## Commit Message",
        "```",
        commit.get("message", "")[:3000],
        "```",
        "",
        "## References",
        f"- GitHub: {commit.get('url', '')}",
    ]
    
    if bug_id:
        summary_lines.append(f"- MySQL Bug: https://bugs.mysql.com/bug.php?id={bug_id}")
    
    summary_path = commit_dir / "summary.md"
    with open(summary_path, "w", encoding="utf-8") as f:
        f.write("\n".join(summary_lines))
    
    # Save patch if available
    if patch:
        patch_path = commit_dir / "patch.diff"
        with open(patch_path, "w", encoding="utf-8") as f:
            f.write(patch)
    
    return commit_dir


def main():
    args = parse_args()
    
    output_dir = args.output.resolve()
    output_dir.mkdir(parents=True, exist_ok=True)
    
    session = requests.Session()
    session.headers.update({
        "Accept": "application/vnd.github.cloak-preview",
        "User-Agent": "ConCord-Bug-Collector/1.0",
    })
    
    if args.token:
        session.headers["Authorization"] = f"token {args.token}"
        print("[*] Using GitHub token for authentication")
    
    print(f"[*] Fetching commits from MySQL GitHub repository...")
    print(f"[*] Output directory: {output_dir}")
    print(f"[*] Search queries: {', '.join(SEARCH_QUERIES)}")
    print()
    
    # Collect commits from all searches
    all_commits: Dict[str, Dict] = {}
    
    for repo in MYSQL_REPOS:
        for query in SEARCH_QUERIES:
            if len(all_commits) >= args.limit:
                break
            
            print(f"[+] Searching: {repo} - '{query}'")
            
            commits = search_commits(
                session,
                repo,
                query,
                limit=min(50, args.limit - len(all_commits)),
                throttle=args.throttle,
            )
            
            for commit in commits:
                sha = commit["sha"]
                if sha not in all_commits:
                    all_commits[sha] = commit
            
            print(f"    Found {len(commits)} commits, {len(all_commits)} unique total")
            time.sleep(args.throttle)
        
        if len(all_commits) >= args.limit:
            break
    
    print()
    print(f"[*] Total unique commits found: {len(all_commits)}")
    
    if args.dry_run:
        print("\n[Dry run] Commits:")
        for sha, commit in list(all_commits.items())[:20]:
            msg = commit["message"].split("\n")[0][:70]
            print(f"  {sha[:8]}: {msg}")
        if len(all_commits) > 20:
            print(f"  ... and {len(all_commits) - 20} more")
        return
    
    print()
    print("[*] Fetching patches and saving commit reports...")
    
    saved_count = 0
    commit_items = list(all_commits.items())[:args.limit]
    
    for i, (sha, commit) in enumerate(commit_items):
        print(f"    [{i+1}/{len(commit_items)}] {sha[:8]}...")
        
        patch = fetch_commit_patch(session, commit["repo"], sha, throttle=args.throttle)
        save_commit_report(commit, patch, output_dir)
        saved_count += 1
        
        if saved_count % 20 == 0:
            print(f"    Progress: {saved_count}/{len(commit_items)}")
    
    print()
    print(f"[✓] Done! Saved {saved_count} commits to {output_dir}")


if __name__ == "__main__":
    main()
