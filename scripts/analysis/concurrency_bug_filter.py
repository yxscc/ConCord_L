#!/usr/bin/env python3
"""
Concurrency Bug Filter & Preliminary Classifier

Two-stage LLM pipeline:
  Stage 1 - Filter: Is this a TRUE concurrency defect?
  Stage 2 - Classify: What synchronization error caused it?

Supports all data sources: syzbot, mozilla, mysql_github, linux_kernel CVEs.

Usage:
    python concurrency_bug_filter.py \
        --input-dir ./concurrency_bug_reports \
        --output ./filter_results.json \
        --workers 4

Environment variables:
    OPENAI_API_KEY / CONCORD_LLM_API_KEY / API_KEY
    API_URL  (default: https://jeniya.cn/v1/chat/completions)
    MODEL_NAME (default: gpt-4o)
"""

import argparse
import json
import os
import re
import sys
import time
from pathlib import Path
from typing import Dict, List, Optional, Any
from concurrent.futures import ThreadPoolExecutor, as_completed

import requests
from tqdm import tqdm

# --- Configuration ---
API_KEY = (
    os.environ.get("OPENAI_API_KEY")
    or os.environ.get("CONCORD_LLM_API_KEY")
    or os.environ.get("API_KEY")
    or ""
)
API_URL = os.environ.get("API_URL", "https://jeniya.cn/v1/chat/completions")
MODEL_NAME = os.environ.get("MODEL_NAME", "gpt-4o")

MAX_WORKERS = int(os.environ.get("MAX_WORKERS", "4"))
RETRY_COUNT = int(os.environ.get("RETRY_COUNT", "3"))
RETRY_DELAY = float(os.environ.get("RETRY_DELAY", "5.0"))

MAX_DESCRIPTION_CHARS = 4000
MAX_PATCH_CHARS = 12000
MAX_COMMENTS_CHARS = 4000


def log(msg: str, level: str = "INFO"):
    ts = time.strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{ts}] [{level}] {msg}", flush=True)


# ---------------------------------------------------------------------------
# Prompt
# ---------------------------------------------------------------------------

SYSTEM_PROMPT = """You are an expert in concurrent programming, operating systems, and software security.
Your task is to analyze a bug report and its patch to:
1. Determine whether it is a TRUE CONCURRENCY DEFECT
2. If yes, classify its synchronization error root cause

A TRUE CONCURRENCY DEFECT must satisfy ALL:
- Involves interleaving execution of TWO OR MORE concurrent entities (threads, processes, interrupt handlers, softirqs, tasklets, callbacks, async tasks, work queues)
- The root cause is a synchronization error: missing/incorrect use of locks, barriers, ordering constraints, atomic operations, or lifecycle coordination

NOT a concurrency defect:
- Single-threaded logic error
- Memory corruption NOT caused by concurrency
- Configuration / permission issues
- Resource leaks NOT caused by race conditions
- General API misuse without concurrent access

Output ONLY a valid JSON object with these fields:
{
  "is_concurrency_bug": true/false,
  "confidence": "high" | "medium" | "low",

  "violation_form": "data_race" | "atomicity_violation" | "order_violation" | "deadlock" | "not_concurrency",

  "mechanism": "MutualExclusionFailure" | "LifecycleCoordinationFailure" | "StateGateFailure" | "MemoryOrderFailure" | "Deadlock" | "Unknown" | "N/A",
  "mechanism_detail": "Brief description of the specific synchronization error (e.g., 'missing spin_lock around shared counter update', 'use-after-free due to missing cancel_work_sync before kfree')",

  "concurrent_entities": ["entity1", "entity2"],
  "shared_resource": "The shared state/object/variable involved",

  "sync_primitives_in_fix": ["mutex_lock", "spin_lock_bh", "cancel_work_sync", ...],
  "fix_strategy": "Mutex" | "Wait/Drain" | "Gating" | "Ordering" | "Refactor" | "Unknown" | "N/A",

  "reason": "2-3 sentence explanation of the concurrency bug and its root cause"
}

IMPORTANT RULES:
- If is_concurrency_bug is false, set mechanism/fix_strategy to "N/A" and violation_form to "not_concurrency"
- mechanism_detail should be specific enough to understand the synchronization error without reading the patch
- sync_primitives_in_fix: list the actual synchronization primitives ADDED or CHANGED in the patch (empty list if not a concurrency bug)
- Base your analysis primarily on the PATCH CONTENT (the diff shows what was wrong and how it was fixed)
"""

USER_PROMPT_TEMPLATE = """Analyze this bug report and determine if it is a TRUE CONCURRENCY DEFECT. If yes, classify its synchronization error root cause.

--- BUG INFO ---
ID: {bug_id}
Source: {source}
Description: {description}
--- END BUG INFO ---

{patch_section}

{comments_section}

Based on the above, output ONLY the JSON classification."""


# ---------------------------------------------------------------------------
# Data loading — handles all sources
# ---------------------------------------------------------------------------

def find_all_bug_dirs(input_dir: Path) -> List[Path]:
    """Find all bug directories under input_dir (supports nested source dirs)."""
    bug_dirs = []
    for root, dirs, files in os.walk(input_dir):
        if "metadata.json" in files:
            bug_dirs.append(Path(root))
    return sorted(bug_dirs)


def _read_file(path: Path, max_chars: int = 0) -> str:
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
        if max_chars and len(text) > max_chars:
            return text[:max_chars] + "\n... (truncated)\n"
        return text
    except Exception:
        return ""


def _extract_commit_message_from_diff(patch_text: str) -> str:
    """Extract commit message from email-style patch."""
    if not patch_text:
        return ""
    lines = patch_text.splitlines()
    subject_idx = None
    for i, ln in enumerate(lines[:100]):
        if ln.startswith("Subject:") or ln.startswith("# HG changeset patch"):
            subject_idx = i
            break
    if subject_idx is None:
        return ""
    end_idx = None
    for j in range(subject_idx + 1, min(len(lines), subject_idx + 100)):
        if lines[j].startswith("diff --git ") or lines[j].startswith("diff -r "):
            end_idx = j
            break
    if end_idx is None:
        end_idx = min(len(lines), subject_idx + 60)
    return "\n".join(lines[subject_idx:end_idx]).strip()


def _extract_key_diff_lines(patch_text: str, max_lines: int = 200) -> str:
    """Extract the most informative diff lines from a patch."""
    if not patch_text:
        return ""
    lines = patch_text.splitlines()
    result = []
    current_file = ""
    for line in lines:
        if line.startswith("diff --git ") or line.startswith("diff -r "):
            current_file = line
            result.append(line)
        elif line.startswith("@@"):
            result.append(line)
        elif line.startswith("+") or line.startswith("-"):
            if not line.startswith("+++") and not line.startswith("---"):
                result.append(line)
        if len(result) >= max_lines:
            result.append("... (truncated)")
            break
    return "\n".join(result)


def load_bug_data(bug_dir: Path) -> Optional[Dict[str, Any]]:
    """Load bug data from any source."""
    metadata_path = bug_dir / "metadata.json"
    try:
        with open(metadata_path, "r", encoding="utf-8") as f:
            metadata = json.load(f)
    except Exception:
        return None

    bug_id = metadata.get("id") or bug_dir.name
    source = metadata.get("source", "unknown")

    # --- Extract description ---
    description = ""

    # CVE descriptions
    for desc in metadata.get("cve", {}).get("descriptions", []):
        if desc.get("lang") == "en":
            description = desc.get("value", "")
            break

    # Syzbot
    if not description and "syzbot_data" in metadata:
        sd = metadata["syzbot_data"]
        parts = [sd.get("title", "")]
        if sd.get("crash_type"):
            parts.append(f"Crash type: {sd['crash_type']}")
        if sd.get("subsystem"):
            parts.append(f"Subsystem: {sd['subsystem']}")
        description = "\n".join(p for p in parts if p)

    # Mozilla Bugzilla
    if not description and "bugzilla_data" in metadata:
        bd = metadata["bugzilla_data"]
        parts = [bd.get("summary", "")]
        if bd.get("component"):
            parts.append(f"Component: {bd['component']}")
        if bd.get("product"):
            parts.append(f"Product: {bd['product']}")
        description = "\n".join(p for p in parts if p)

    # MySQL GitHub
    if not description and "github_data" in metadata:
        gd = metadata["github_data"]
        description = gd.get("message", "")

    if not description:
        return None

    # --- Load patch ---
    patch_section = ""
    patch_path = bug_dir / "patch.diff"
    if patch_path.exists():
        raw_patch = _read_file(patch_path, max_chars=60000)
        if raw_patch and "<!DOCTYPE" not in raw_patch[:200]:
            commit_msg = _extract_commit_message_from_diff(raw_patch)
            key_diff = _extract_key_diff_lines(raw_patch, max_lines=200)
            
            parts = []
            if commit_msg:
                parts.append(f"COMMIT MESSAGE:\n{commit_msg}")
            if key_diff:
                parts.append(f"KEY DIFF LINES:\n{key_diff}")
            patch_section = "\n\n".join(parts)

    # Also try patch_context.json for structured changed_lines
    if not patch_section:
        ctx_path = bug_dir / "patch_context.json"
        if ctx_path.exists():
            try:
                with open(ctx_path) as f:
                    ctx = json.load(f)
                parts = []
                for sec in ctx.get("sections", [])[:3]:
                    cm = sec.get("commit_message", "")
                    if cm:
                        parts.append(f"COMMIT MESSAGE:\n{cm[:2000]}")
                    for fi in sec.get("files", [])[:5]:
                        fp = fi.get("path", "")
                        cl = fi.get("changed_lines", [])
                        if cl:
                            parts.append(f"File: {fp}\n" + "\n".join(cl[:60]))
                patch_section = "\n\n".join(parts)
            except Exception:
                pass

    # --- Load comments (mozilla) ---
    comments_section = ""
    comments_path = bug_dir / "comments.json"
    if comments_path.exists():
        try:
            with open(comments_path, "r", encoding="utf-8") as f:
                comments = json.load(f)
            relevant = []
            for c in comments:
                text = c.get("text", "")
                if not text:
                    continue
                tl = text.lower()
                if any(kw in tl for kw in [
                    "race", "lock", "thread", "mutex", "deadlock", "atomic",
                    "concurrent", "synchron", "data race", "use-after",
                    "order", "barrier", "spin_lock", "rcu", "fix",
                    "patch", "crash", "null pointer", "uaf"
                ]):
                    relevant.append(text[:800])
            if relevant:
                comments_section = "\n---\n".join(relevant[:8])
        except Exception:
            pass

    # Truncate to budget
    if len(description) > MAX_DESCRIPTION_CHARS:
        description = description[:MAX_DESCRIPTION_CHARS] + "..."
    if len(patch_section) > MAX_PATCH_CHARS:
        patch_section = patch_section[:MAX_PATCH_CHARS] + "\n... (truncated)"
    if len(comments_section) > MAX_COMMENTS_CHARS:
        comments_section = comments_section[:MAX_COMMENTS_CHARS] + "\n... (truncated)"

    return {
        "id": bug_id,
        "dir": str(bug_dir),
        "source": source,
        "description": description,
        "patch_section": patch_section,
        "comments_section": comments_section,
        "has_patch": bool(patch_section),
    }


# ---------------------------------------------------------------------------
# LLM classification
# ---------------------------------------------------------------------------

def classify_bug(bug_data: Dict[str, Any], session: requests.Session, rate_delay: float = 0.0) -> Dict[str, Any]:
    """Call LLM to classify a bug."""
    if rate_delay > 0:
        time.sleep(rate_delay)
    bug_id = bug_data["id"]

    patch_block = ""
    if bug_data["patch_section"]:
        patch_block = f"--- PATCH CONTENT ---\n{bug_data['patch_section']}\n--- END PATCH ---"

    comments_block = ""
    if bug_data["comments_section"]:
        comments_block = f"--- DEVELOPER COMMENTS (excerpts) ---\n{bug_data['comments_section']}\n--- END COMMENTS ---"

    user_prompt = USER_PROMPT_TEMPLATE.format(
        bug_id=bug_id,
        source=bug_data["source"],
        description=bug_data["description"],
        patch_section=patch_block,
        comments_section=comments_block,
    )

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
    }
    payload = {
        "model": MODEL_NAME,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_prompt},
        ],
        "temperature": 0.1,
        "max_tokens": 800,
    }

    result = {
        "id": bug_id,
        "source": bug_data["source"],
        "has_patch": bug_data["has_patch"],
        "classification": None,
        "error": None,
    }

    for attempt in range(RETRY_COUNT):
        try:
            resp = session.post(API_URL, headers=headers, json=payload, timeout=120)

            if resp.status_code == 429:
                wait = 30 * (2 ** attempt)
                log(f"{bug_id}: Rate limited, waiting {wait}s", "WARN")
                time.sleep(wait)
                continue

            resp.raise_for_status()

            content = resp.json()["choices"][0]["message"]["content"].strip()
            content = re.sub(r"```(?:json)?\s*", "", content)
            content = re.sub(r"\s*```", "", content)

            classification = json.loads(content)
            result["classification"] = classification
            return result

        except json.JSONDecodeError as e:
            log(f"{bug_id}: JSON parse error (attempt {attempt+1}): {e}", "WARN")
            result["error"] = f"JSON parse error: {e}"
        except requests.RequestException as e:
            log(f"{bug_id}: Request error (attempt {attempt+1}): {e}", "WARN")
            result["error"] = f"Request error: {e}"
            time.sleep(RETRY_DELAY * (attempt + 1))
        except Exception as e:
            log(f"{bug_id}: Unexpected error (attempt {attempt+1}): {e}", "WARN")
            result["error"] = f"Unexpected: {e}"
            break

    return result


# ---------------------------------------------------------------------------
# Save / Stats
# ---------------------------------------------------------------------------

def _save_results(output_path: Path, results: List[Dict], stats: Dict):
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump({"stats": stats, "results": results}, f, indent=2, ensure_ascii=False)


def _print_stats(stats: Dict):
    log("=" * 60)
    log(f"Total processed:        {stats['processed']}")
    log(f"True concurrency bugs:  {stats['true_concurrency']}")
    log(f"  - data_race:          {stats.get('data_race', 0)}")
    log(f"  - atomicity_violation:{stats.get('atomicity_violation', 0)}")
    log(f"  - order_violation:    {stats.get('order_violation', 0)}")
    log(f"  - deadlock:           {stats.get('deadlock', 0)}")
    log(f"Not concurrency:        {stats['not_concurrency']}")
    log(f"Errors:                 {stats['errors']}")
    log(f"With patch:             {stats.get('with_patch', 0)}")
    log(f"Without patch:          {stats.get('without_patch', 0)}")


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--input-dir", type=Path, required=True,
                        help="Root directory (can contain sub-dirs: syzbot/, mozilla/, mysql_github/)")
    parser.add_argument("--output", type=Path, default=Path("filter_results.json"))
    parser.add_argument("--limit", type=int, default=0, help="Max bugs to process (0=all)")
    parser.add_argument("--workers", type=int, default=MAX_WORKERS)
    parser.add_argument("--resume", action="store_true", help="Skip already processed IDs")
    parser.add_argument("--source", type=str, default="",
                        help="Only process this source subdir (e.g. 'syzbot')")
    parser.add_argument("--require-patch", action="store_true",
                        help="Only process bugs that have a patch")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    if not API_KEY and not args.dry_run:
        log("Missing API key. Set OPENAI_API_KEY or CONCORD_LLM_API_KEY.", "ERROR")
        sys.exit(1)

    log(f"Input: {args.input_dir}")
    log(f"Output: {args.output}")
    log(f"Model: {MODEL_NAME}")
    log(f"Workers: {args.workers}")
    if args.source:
        log(f"Source filter: {args.source}")
    if args.require_patch:
        log(f"Require patch: yes")

    # Find bug dirs
    if args.source:
        search_dir = args.input_dir / args.source
    else:
        search_dir = args.input_dir
    bug_dirs = find_all_bug_dirs(search_dir)
    log(f"Found {len(bug_dirs)} bug directories")

    if args.limit > 0:
        bug_dirs = bug_dirs[:args.limit]
        log(f"Limited to {len(bug_dirs)}")

    # Resume support
    processed_ids = set()
    existing_results = []
    if args.resume and args.output.exists():
        try:
            with open(args.output) as f:
                data = json.load(f)
            existing_results = data.get("results", [])
            processed_ids = {r["id"] for r in existing_results}
            log(f"Resuming: {len(processed_ids)} already done")
        except Exception as e:
            log(f"Failed to load existing: {e}", "WARN")

    # Load data
    bugs = []
    skipped_no_data = 0
    skipped_no_patch = 0
    for bd in tqdm(bug_dirs, desc="Loading"):
        bug_data = load_bug_data(bd)
        if not bug_data:
            skipped_no_data += 1
            continue
        if bug_data["id"] in processed_ids:
            continue
        if args.require_patch and not bug_data["has_patch"]:
            skipped_no_patch += 1
            continue
        bugs.append(bug_data)

    log(f"Loaded {len(bugs)} bugs to process (skipped: {skipped_no_data} no data, {skipped_no_patch} no patch)")

    if args.dry_run:
        log("[Dry run] Samples:")
        for b in bugs[:5]:
            log(f"  {b['id']} ({b['source']}): patch={b['has_patch']} desc={b['description'][:60]}...")
        log(f"  Source breakdown: { {s: sum(1 for b in bugs if b['source']==s) for s in set(b['source'] for b in bugs)} }")
        return

    # Process
    results = existing_results.copy()
    session = requests.Session()

    stats = {
        "processed": len(existing_results),
        "true_concurrency": sum(1 for r in existing_results if r.get("classification", {}).get("is_concurrency_bug")),
        "not_concurrency": sum(1 for r in existing_results
                               if r.get("classification") and not r["classification"].get("is_concurrency_bug")),
        "errors": sum(1 for r in existing_results if r.get("error")),
        "with_patch": sum(1 for r in existing_results if r.get("has_patch")),
        "without_patch": sum(1 for r in existing_results if not r.get("has_patch")),
    }

    with ThreadPoolExecutor(max_workers=args.workers) as executor:
        rate_delay = 3.0 if args.workers > 1 else 1.5
        futures = {executor.submit(classify_bug, b, session, rate_delay): b for b in bugs}

        for future in tqdm(as_completed(futures), total=len(futures), desc="Classifying"):
            r = future.result()
            results.append(r)
            stats["processed"] += 1

            if r.get("has_patch"):
                stats["with_patch"] = stats.get("with_patch", 0) + 1
            else:
                stats["without_patch"] = stats.get("without_patch", 0) + 1

            if r.get("error"):
                stats["errors"] += 1
            elif r.get("classification", {}).get("is_concurrency_bug"):
                stats["true_concurrency"] += 1
                vf = r["classification"].get("violation_form", "")
                stats[vf] = stats.get(vf, 0) + 1
            else:
                stats["not_concurrency"] += 1

            if stats["processed"] % 50 == 0:
                _save_results(args.output, results, stats)
                log(f"Progress: {stats['processed']}/{len(bugs)+len(existing_results)} "
                    f"(concurrency: {stats['true_concurrency']})")

    _save_results(args.output, results, stats)
    _print_stats(stats)
    log(f"Results saved to: {args.output}")


if __name__ == "__main__":
    main()
