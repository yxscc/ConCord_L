#!/usr/bin/env python3
"""
Fetch patches and code context for bug reports from various sources.

This script:
1. Downloads patch files from commit URLs found in metadata
2. Extracts code context (before/after functions, changed lines)
3. Works with Mozilla, Syzbot, and MySQL GitHub data

Usage:
    export GITHUB_TOKEN="your_token"
    python fetch_patches_for_bugs.py --input-dir ./concurrency_bug_reports --workers 4
"""

import argparse
import json
import os
import re
import sys
import time
from pathlib import Path
from typing import Dict, List, Optional, Any, Tuple
from concurrent.futures import ThreadPoolExecutor, as_completed

import requests
from tqdm import tqdm

# --- Configuration ---
GITHUB_TOKEN = os.environ.get("GITHUB_TOKEN", "")
MAX_PATCH_SIZE = 500000  # 500KB
MAX_CONTEXT_CHARS = 25000
MAX_FUNCTION_CHARS = 8000

HEADERS = {
    "User-Agent": "ConCord-Research/1.0",
    "Accept": "application/vnd.github.v3+json",
}


def log(msg: str, level: str = "INFO"):
    ts = time.strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{ts}] [{level}] {msg}", flush=True)


# --- Patch fetching ---

def extract_commit_urls(metadata: Dict) -> List[str]:
    """Extract all commit URLs from metadata"""
    urls = []
    
    # From CVE references
    refs = metadata.get("cve", {}).get("references", [])
    for ref in refs:
        url = ref.get("url", "")
        if is_commit_url(url):
            urls.append(url)
    
    # From syzbot fix_commits
    syzbot = metadata.get("syzbot_data", {})
    for commit in syzbot.get("fix_commits", []):
        url = commit.get("url", "")
        if url:
            urls.append(url)
    
    # From bugzilla see_also
    bugzilla = metadata.get("bugzilla_data", {})
    for url in bugzilla.get("see_also", []):
        if is_commit_url(url):
            urls.append(url)
    
    # From github_data
    github = metadata.get("github_data", {})
    if github.get("sha") and github.get("repo"):
        urls.append(f"https://github.com/{github['repo']}/commit/{github['sha']}")
    
    return list(set(urls))


def is_commit_url(url: str) -> bool:
    """Check if URL is a commit URL"""
    if not url:
        return False
    return (
        ("github.com" in url and "/commit/" in url) or
        ("git.kernel.org" in url and ("/commit/" in url or "?id=" in url))
    )


def parse_github_url(url: str) -> Optional[Tuple[str, str, str]]:
    """Parse GitHub URL to (owner, repo, sha)"""
    m = re.search(r"github\.com/([^/]+)/([^/]+)/commit/([0-9a-f]{7,40})", url)
    if m:
        return m.group(1), m.group(2), m.group(3)
    return None


def fetch_patch_from_github(url: str, session: requests.Session) -> Optional[str]:
    """Fetch patch content from GitHub commit URL"""
    parsed = parse_github_url(url)
    if not parsed:
        return None
    
    owner, repo, sha = parsed
    patch_url = f"https://github.com/{owner}/{repo}/commit/{sha}.patch"
    
    try:
        resp = session.get(patch_url, timeout=30)
        if resp.status_code == 200 and len(resp.text) < MAX_PATCH_SIZE:
            if not looks_like_html(resp.text):
                return resp.text
    except Exception as e:
        pass
    
    return None


def fetch_patch_from_kernel_org(url: str, session: requests.Session) -> Optional[str]:
    """Fetch patch from git.kernel.org, with GitHub mirror fallback"""
    # Extract commit hash
    m = re.search(r"(?:/commit/\?id=|/c/)([0-9a-f]{40})", url)
    if not m:
        return None
    
    sha = m.group(1)
    
    # Try GitHub mirrors first (more reliable)
    mirrors = [
        f"https://github.com/torvalds/linux/commit/{sha}.patch",
        f"https://github.com/gregkh/linux/commit/{sha}.patch",
    ]
    
    for mirror_url in mirrors:
        try:
            resp = session.get(mirror_url, timeout=30)
            if resp.status_code == 200 and not looks_like_html(resp.text):
                return resp.text
        except:
            pass
    
    return None


def looks_like_html(text: str) -> bool:
    """Check if text looks like HTML instead of a patch"""
    if not text:
        return True
    head = text.strip()[:200].lower()
    return head.startswith("<!doctype") or head.startswith("<html")


def fetch_patch(url: str, session: requests.Session) -> Optional[str]:
    """Fetch patch from any supported URL"""
    if "github.com" in url:
        return fetch_patch_from_github(url, session)
    elif "git.kernel.org" in url:
        return fetch_patch_from_kernel_org(url, session)
    return None


# --- Code context extraction ---

def fetch_file_content(owner: str, repo: str, sha: str, path: str, session: requests.Session) -> Optional[str]:
    """Fetch file content from GitHub at a specific commit"""
    url = f"https://raw.githubusercontent.com/{owner}/{repo}/{sha}/{path}"
    try:
        resp = session.get(url, timeout=30)
        if resp.status_code == 200:
            return resp.text
    except:
        pass
    return None


def get_parent_sha(owner: str, repo: str, sha: str, session: requests.Session) -> Optional[str]:
    """Get parent commit SHA"""
    url = f"https://api.github.com/repos/{owner}/{repo}/commits/{sha}"
    try:
        resp = session.get(url, timeout=30)
        if resp.status_code == 200:
            data = resp.json()
            parents = data.get("parents", [])
            if parents:
                return parents[0].get("sha")
    except:
        pass
    return None


def parse_diff_hunks(patch_text: str) -> List[Dict]:
    """Parse patch to extract file paths and changed line info"""
    results = []
    current = None
    
    for line in patch_text.splitlines():
        if line.startswith("diff --git"):
            m = re.match(r"diff --git a/(.*?) b/(.*?)$", line)
            if m:
                if current:
                    results.append(current)
                current = {
                    "path": m.group(2),
                    "hunks": [],
                    "changed_lines": [],
                }
        elif current and line.startswith("@@"):
            m = re.match(r"@@\s+-(\d+)(?:,\d+)?\s+\+(\d+)(?:,\d+)?\s+@@", line)
            if m:
                current["hunks"].append({
                    "old_start": int(m.group(1)),
                    "new_start": int(m.group(2)),
                })
        elif current and (line.startswith("+") or line.startswith("-")):
            if not line.startswith("+++") and not line.startswith("---"):
                current["changed_lines"].append(line)
    
    if current:
        results.append(current)
    
    return results


FUNC_PATTERN = re.compile(
    r"^\s*(?:static\s+)?(?:inline\s+)?(?:[\w\*\s]+\s+)?(\w+)\s*\([^;]*\)\s*\{",
    re.MULTILINE
)


def find_enclosing_function(lines: List[str], target_line: int) -> Optional[Dict]:
    """Find the function containing the target line"""
    func_starts = []
    
    for i, line in enumerate(lines):
        if FUNC_PATTERN.match(line):
            m = FUNC_PATTERN.match(line)
            if m:
                func_starts.append((i, m.group(1)))
    
    # Find the function that contains target_line
    for idx, (start_line, func_name) in enumerate(func_starts):
        # Determine end of function (next function start or brace matching)
        end_line = len(lines)
        if idx + 1 < len(func_starts):
            end_line = func_starts[idx + 1][0]
        
        if start_line <= target_line < end_line:
            # Extract function body with context
            func_end = min(start_line + 200, end_line)  # Limit function size
            code = "\n".join(lines[start_line:func_end])
            if len(code) > MAX_FUNCTION_CHARS:
                code = code[:MAX_FUNCTION_CHARS] + "\n/* ... truncated ... */"
            
            return {
                "name": func_name,
                "start_line": start_line + 1,
                "end_line": func_end,
                "code": code,
            }
    
    return None


def build_patch_context(patch_text: str, session: requests.Session) -> Dict:
    """Build code context from patch"""
    context = {
        "files": [],
        "commit_message": "",
    }
    
    # Extract commit message
    lines = patch_text.splitlines()
    msg_lines = []
    in_msg = False
    for line in lines[:100]:
        if line.startswith("Subject:"):
            in_msg = True
            msg_lines.append(line[8:].strip())
        elif in_msg:
            if line.startswith("diff --git"):
                break
            msg_lines.append(line)
    context["commit_message"] = "\n".join(msg_lines).strip()[:2000]
    
    # Parse hunks
    files = parse_diff_hunks(patch_text)
    
    # Try to get GitHub info for fetching file contents
    github_info = None
    m = re.search(r"github\.com/([^/]+)/([^/]+)/commit/([0-9a-f]+)", patch_text)
    if m:
        github_info = (m.group(1), m.group(2), m.group(3))
    
    for f in files:
        file_ctx = {
            "path": f["path"],
            "changed_lines": f["changed_lines"][:100],  # Limit
            "hunks": f["hunks"],
            "functions": [],
        }
        
        # Try to fetch file and extract function context
        if github_info and f["hunks"]:
            owner, repo, sha = github_info
            parent_sha = get_parent_sha(owner, repo, sha, session)
            
            # Fetch after (new) version
            after_content = fetch_file_content(owner, repo, sha, f["path"], session)
            if after_content:
                after_lines = after_content.splitlines()
                for hunk in f["hunks"][:3]:  # Limit hunks
                    func = find_enclosing_function(after_lines, hunk["new_start"] - 1)
                    if func:
                        func["version"] = "after"
                        file_ctx["functions"].append(func)
            
            # Fetch before (old) version
            if parent_sha:
                before_content = fetch_file_content(owner, repo, parent_sha, f["path"], session)
                if before_content:
                    before_lines = before_content.splitlines()
                    for hunk in f["hunks"][:3]:
                        func = find_enclosing_function(before_lines, hunk["old_start"] - 1)
                        if func:
                            func["version"] = "before"
                            file_ctx["functions"].append(func)
        
        context["files"].append(file_ctx)
    
    return context


# --- Main processing ---

def process_bug_dir(bug_dir: Path, session: requests.Session, overwrite: bool = False) -> Dict:
    """Process a single bug directory"""
    result = {
        "id": bug_dir.name,
        "patch_found": False,
        "context_extracted": False,
        "commit_urls": [],
        "error": None,
    }
    
    metadata_path = bug_dir / "metadata.json"
    patch_path = bug_dir / "patch.diff"
    context_path = bug_dir / "patch_context.json"
    context_md_path = bug_dir / "patch_context.md"
    
    # Skip if already has patch and not overwriting
    if patch_path.exists() and not overwrite:
        result["patch_found"] = True
        if context_path.exists():
            result["context_extracted"] = True
        return result
    
    try:
        with open(metadata_path) as f:
            metadata = json.load(f)
    except Exception as e:
        result["error"] = f"Failed to load metadata: {e}"
        return result
    
    # Extract commit URLs
    commit_urls = extract_commit_urls(metadata)
    result["commit_urls"] = commit_urls
    
    if not commit_urls:
        result["error"] = "No commit URLs found"
        return result
    
    # Fetch patches
    patches = []
    for url in commit_urls:
        patch = fetch_patch(url, session)
        if patch:
            patches.append({
                "url": url,
                "content": patch,
            })
    
    if not patches:
        result["error"] = "Failed to fetch any patches"
        return result
    
    # Combine patches
    combined_patch = ""
    for p in patches:
        combined_patch += f"\n\n# --- Patch from: {p['url']} ---\n\n"
        combined_patch += p["content"]
    
    # Save patch
    with open(patch_path, "w") as f:
        f.write(combined_patch)
    result["patch_found"] = True
    
    # Extract context
    context = {"sections": []}
    for p in patches:
        section = build_patch_context(p["content"], session)
        section["source_url"] = p["url"]
        context["sections"].append(section)
    
    # Save context JSON
    with open(context_path, "w") as f:
        json.dump(context, f, indent=2, ensure_ascii=False)
    
    # Save context markdown
    md_lines = [f"# Patch Context: {bug_dir.name}\n"]
    for i, sec in enumerate(context["sections"], 1):
        md_lines.append(f"\n## Section {i}\n")
        md_lines.append(f"- **Source**: {sec.get('source_url', 'N/A')}\n")
        
        if sec.get("commit_message"):
            md_lines.append(f"\n### Commit Message\n```\n{sec['commit_message']}\n```\n")
        
        for f in sec.get("files", []):
            md_lines.append(f"\n### File: `{f['path']}`\n")
            
            if f.get("changed_lines"):
                md_lines.append("\n**Changed lines:**\n```diff\n")
                md_lines.extend(line + "\n" for line in f["changed_lines"][:50])
                if len(f["changed_lines"]) > 50:
                    md_lines.append("... (truncated)\n")
                md_lines.append("```\n")
            
            for func in f.get("functions", []):
                md_lines.append(f"\n**{func['version'].title()} function: `{func['name']}`** (L{func['start_line']}-L{func['end_line']})\n")
                md_lines.append(f"```c\n{func['code']}\n```\n")
    
    with open(context_md_path, "w") as f:
        f.write("".join(md_lines))
    
    result["context_extracted"] = True
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--input-dir",
        type=Path,
        default=Path("/home/ConCord/concurrency_bug_reports"),
        help="Input directory containing bug reports",
    )
    parser.add_argument(
        "--source",
        type=str,
        default="all",
        choices=["all", "mozilla", "syzbot", "mysql_github"],
        help="Which data source to process",
    )
    parser.add_argument(
        "--workers",
        type=int,
        default=4,
        help="Number of parallel workers",
    )
    parser.add_argument(
        "--overwrite",
        action="store_true",
        help="Overwrite existing patches",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=0,
        help="Limit number of bugs to process (0 = no limit)",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Only show what would be done",
    )
    args = parser.parse_args()
    
    # Setup session
    session = requests.Session()
    session.headers.update(HEADERS)
    if GITHUB_TOKEN:
        session.headers["Authorization"] = f"token {GITHUB_TOKEN}"
        log("Using GitHub token for authentication")
    else:
        log("No GitHub token - may hit rate limits", "WARN")
    
    # Find bug directories
    sources = ["mozilla", "syzbot", "mysql_github"] if args.source == "all" else [args.source]
    bug_dirs = []
    
    for source in sources:
        source_dir = args.input_dir / source
        if source_dir.exists():
            for d in source_dir.iterdir():
                if d.is_dir() and (d / "metadata.json").exists():
                    bug_dirs.append(d)
    
    log(f"Found {len(bug_dirs)} bug directories")
    
    if args.limit > 0:
        bug_dirs = bug_dirs[:args.limit]
        log(f"Limited to {len(bug_dirs)} bugs")
    
    if args.dry_run:
        for d in bug_dirs[:10]:
            log(f"  Would process: {d.name}")
        if len(bug_dirs) > 10:
            log(f"  ... and {len(bug_dirs) - 10} more")
        return
    
    # Process bugs
    stats = {
        "total": len(bug_dirs),
        "patch_found": 0,
        "context_extracted": 0,
        "no_urls": 0,
        "fetch_failed": 0,
        "already_done": 0,
    }
    
    with ThreadPoolExecutor(max_workers=args.workers) as executor:
        futures = {
            executor.submit(process_bug_dir, d, session, args.overwrite): d
            for d in bug_dirs
        }
        
        for future in tqdm(as_completed(futures), total=len(futures), desc="Processing"):
            result = future.result()
            
            if result.get("patch_found"):
                stats["patch_found"] += 1
            if result.get("context_extracted"):
                stats["context_extracted"] += 1
            if result.get("error") == "No commit URLs found":
                stats["no_urls"] += 1
            elif result.get("error"):
                stats["fetch_failed"] += 1
    
    log("=" * 60)
    log("Processing complete!")
    log(f"  Total: {stats['total']}")
    log(f"  Patches found: {stats['patch_found']}")
    log(f"  Context extracted: {stats['context_extracted']}")
    log(f"  No commit URLs: {stats['no_urls']}")
    log(f"  Fetch failed: {stats['fetch_failed']}")


if __name__ == "__main__":
    main()
