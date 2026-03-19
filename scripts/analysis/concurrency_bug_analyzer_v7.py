#!/usr/bin/env python3
"""
Concurrency Bug Analyzer V7

Performs detailed analysis on filtered concurrency bugs using the V7 template.
Reads from filter_results_concurrency_only.json and produces structured YAML analysis.

Usage:
    python concurrency_bug_analyzer_v7.py \
        --input ./filter_results_concurrency_only.json \
        --output-dir ./analysis_results_v7 \
        --workers 1

Environment variables:
    OPENAI_API_KEY / CONCORD_LLM_API_KEY / API_KEY
    API_URL  (default: https://jeniya.cn/v1/chat/completions)
    MODEL_NAME (default: claude-opus-4-6)
"""

import argparse
import json
import os
import re
import sys
import time
import yaml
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
MODEL_NAME = os.environ.get("MODEL_NAME", "claude-opus-4-6")

RETRY_COUNT = int(os.environ.get("RETRY_COUNT", "3"))
RETRY_DELAY = float(os.environ.get("RETRY_DELAY", "5.0"))
RATE_DELAY = float(os.environ.get("RATE_DELAY", "1.5"))

MAX_PATCH_CHARS = 15000
MAX_DESCRIPTION_CHARS = 4000

TEMPLATE_PATH = os.environ.get("TEMPLATE_PATH", "/home/ConCord/scripts/config/analysis_template_v7.yml")
BUG_REPORTS_DIR = Path(os.environ.get("BUG_REPORTS_DIR", "/home/ConCord/concurrency_bug_reports"))


def log(msg: str, level: str = "INFO"):
    ts = time.strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{ts}] [{level}] {msg}", flush=True)


def load_template() -> str:
    with open(TEMPLATE_PATH, "r") as f:
        return f.read()


# ---------------------------------------------------------------------------
# System Prompt
# ---------------------------------------------------------------------------

SYSTEM_PROMPT = """You are an expert in concurrent programming, operating systems, and synchronization mechanisms.
Your task is to analyze a concurrency bug and fill out a structured YAML template.

You will be given:
1. Bug description/title
2. Patch content (the fix)
3. Initial classification from a previous pass

Based on the PATCH CONTENT (which shows what was wrong and how it was fixed), fill out the template accurately.

CRITICAL RULES:
- Output ONLY valid YAML, no markdown fences, no extra text
- Use ONLY the controlled vocabularies specified in the template comments
- If you cannot determine a field with confidence, use "Unknown"
- sync_error_detail and fix_detail should be concise (1-2 sentences)
- sync_primitives_involved should list the actual primitives from the patch (e.g., mutex_lock, spin_lock_bh, cancel_work_sync)
"""


# ---------------------------------------------------------------------------
# User Prompt
# ---------------------------------------------------------------------------

USER_PROMPT_TEMPLATE = """Analyze this concurrency bug and fill out the YAML template.

--- BUG INFO ---
ID: {bug_id}
System: {system}
Source: {source}
Description: {description}

Initial Classification:
- Violation Form: {initial_violation_form}
- Mechanism: {initial_mechanism}
- Fix Strategy: {initial_fix_strategy}
--- END BUG INFO ---

{patch_section}

--- YAML TEMPLATE (fill this) ---
{template}
--- END TEMPLATE ---

CONTROLLED VOCABULARIES:

1. violation_form: [DataRace, AtomicityViolation, OrderViolation, Deadlock, Unknown]

2. sync_error: [Missing_Lock, Inadequate_Lock, Lock_Order_Violation, Missing_Wait_Drain, Missing_Barrier, Atomicity_Gap, Missing_Signal_Notify, Unknown]

3. primitive_category: [Explicit_Lock, Implicit_API, Ordering_Primitive, Atomic_Op, Ad_Hoc, Unknown]

4. fix_strategy: [Add_Lock, Change_Lock, Reorder_Lock, Add_Wait_Drain, Add_Barrier, Add_Atomic, Add_Signal, Refactor, Unknown]

5. vulnerability_type: [Use-After-Free, Deadlock, Data-Race, Null-Pointer-Dereference, Double-Free, Resource-Leak, Incorrect-Synchronization, Other, Unknown]

Output ONLY the filled YAML, no other text."""


# ---------------------------------------------------------------------------
# Data Loading
# ---------------------------------------------------------------------------

def find_bug_dir(bug_id: str, source: str) -> Optional[Path]:
    """Find the bug directory based on ID and source."""
    source_map = {
        "syzbot": "syzbot",
        "mozilla_bugzilla": "mozilla",
        "mysql_github": "mysql_github",
    }
    subdir = source_map.get(source, "")
    if subdir:
        candidate = BUG_REPORTS_DIR / subdir / bug_id
        if candidate.exists():
            return candidate
    for subdir in BUG_REPORTS_DIR.iterdir():
        if subdir.is_dir():
            candidate = subdir / bug_id
            if candidate.exists():
                return candidate
    return None


def load_patch_content(bug_dir: Path) -> str:
    """Load and format patch content from bug directory."""
    patch_path = bug_dir / "patch.diff"
    if not patch_path.exists():
        return ""
    
    try:
        raw = patch_path.read_text(encoding="utf-8", errors="replace")
        if "<!DOCTYPE" in raw[:200]:
            return ""
        
        lines = raw.splitlines()
        result = []
        
        # Extract commit message
        for i, line in enumerate(lines[:100]):
            if line.startswith("Subject:") or line.startswith("# HG changeset patch"):
                end_idx = i + 1
                for j in range(i + 1, min(len(lines), i + 80)):
                    if lines[j].startswith("diff --git") or lines[j].startswith("diff -r"):
                        end_idx = j
                        break
                result.append("COMMIT MESSAGE:")
                result.extend(lines[i:end_idx])
                result.append("")
                break
        
        # Extract key diff lines
        result.append("KEY CHANGES:")
        diff_lines = 0
        for line in lines:
            if line.startswith("diff --git") or line.startswith("diff -r"):
                result.append(line)
            elif line.startswith("@@"):
                result.append(line)
            elif (line.startswith("+") or line.startswith("-")) and not line.startswith("+++") and not line.startswith("---"):
                result.append(line)
                diff_lines += 1
                if diff_lines > 150:
                    result.append("... (truncated)")
                    break
        
        content = "\n".join(result)
        if len(content) > MAX_PATCH_CHARS:
            content = content[:MAX_PATCH_CHARS] + "\n... (truncated)"
        return content
    except Exception:
        return ""


def get_system_from_source(source: str) -> str:
    """Map source to system."""
    mapping = {
        "syzbot": "Linux",
        "mozilla_bugzilla": "Firefox",
        "mysql_github": "MySQL",
    }
    return mapping.get(source, "Unknown")


# ---------------------------------------------------------------------------
# LLM Analysis
# ---------------------------------------------------------------------------

def analyze_bug(bug_result: Dict, template: str, session: requests.Session) -> Dict[str, Any]:
    """Analyze a single bug with LLM."""
    time.sleep(RATE_DELAY)
    
    bug_id = bug_result["id"]
    source = bug_result.get("source", "unknown")
    classification = bug_result.get("classification", {})
    
    # Find bug directory and load patch
    bug_dir = find_bug_dir(bug_id, source)
    patch_content = ""
    if bug_dir:
        patch_content = load_patch_content(bug_dir)
    
    patch_section = ""
    if patch_content:
        patch_section = f"--- PATCH CONTENT ---\n{patch_content}\n--- END PATCH ---"
    
    # Build description from classification
    description = classification.get("reason", "")
    if not description:
        description = f"{classification.get('violation_form', 'Unknown')} bug"
    
    # Pre-fill template with metadata
    system = get_system_from_source(source)
    
    user_prompt = USER_PROMPT_TEMPLATE.format(
        bug_id=bug_id,
        system=system,
        source=source,
        description=description[:MAX_DESCRIPTION_CHARS],
        initial_violation_form=classification.get("violation_form", "Unknown"),
        initial_mechanism=classification.get("mechanism", "Unknown"),
        initial_fix_strategy=classification.get("fix_strategy", "Unknown"),
        patch_section=patch_section,
        template=template,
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
        "max_tokens": 2000,
    }
    
    result = {
        "bug_id": bug_id,
        "source": source,
        "system": system,
        "has_patch": bool(patch_content),
        "analysis": None,
        "error": None,
    }
    
    for attempt in range(RETRY_COUNT):
        try:
            resp = session.post(API_URL, headers=headers, json=payload, timeout=180)
            
            if resp.status_code == 429:
                wait = 30 * (2 ** attempt)
                log(f"{bug_id}: Rate limited, waiting {wait}s", "WARN")
                time.sleep(wait)
                continue
            
            resp.raise_for_status()
            
            content = resp.json()["choices"][0]["message"]["content"].strip()
            
            # Remove markdown fences if present
            content = re.sub(r"```(?:yaml)?\s*", "", content)
            content = re.sub(r"\s*```", "", content)
            
            # Parse YAML
            analysis = yaml.safe_load(content)
            
            # Fill in metadata
            analysis["bug_id"] = bug_id
            analysis["system"] = system
            analysis["source"] = source
            
            result["analysis"] = analysis
            return result
            
        except yaml.YAMLError as e:
            log(f"{bug_id}: YAML parse error (attempt {attempt+1}): {e}", "WARN")
            result["error"] = f"YAML parse error: {e}"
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
# Main
# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--input", type=Path, required=True,
                        help="Input JSON file (filter_results_concurrency_only.json)")
    parser.add_argument("--output-dir", type=Path, default=Path("./analysis_results_v7"),
                        help="Output directory for analysis results")
    parser.add_argument("--workers", type=int, default=1)
    parser.add_argument("--limit", type=int, default=0, help="Max bugs to process (0=all)")
    parser.add_argument("--resume", action="store_true", help="Skip already analyzed bugs")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    
    if not API_KEY and not args.dry_run:
        log("Missing API key.", "ERROR")
        sys.exit(1)
    
    # Load input
    log(f"Loading input from {args.input}")
    with open(args.input) as f:
        data = json.load(f)
    
    bugs = data.get("results", [])
    log(f"Loaded {len(bugs)} concurrency bugs")
    
    if args.limit > 0:
        bugs = bugs[:args.limit]
        log(f"Limited to {len(bugs)}")
    
    # Setup output
    args.output_dir.mkdir(parents=True, exist_ok=True)
    summary_path = args.output_dir / "analysis_summary.json"
    
    # Resume support
    analyzed_ids = set()
    existing_results = []
    if args.resume and summary_path.exists():
        try:
            with open(summary_path) as f:
                existing = json.load(f)
            existing_results = existing.get("results", [])
            analyzed_ids = {r["bug_id"] for r in existing_results if r.get("analysis")}
            log(f"Resuming: {len(analyzed_ids)} already analyzed")
        except Exception as e:
            log(f"Failed to load existing: {e}", "WARN")
    
    bugs_to_process = [b for b in bugs if b["id"] not in analyzed_ids]
    log(f"Bugs to process: {len(bugs_to_process)}")
    
    # Load template
    template = load_template()
    
    if args.dry_run:
        log("[Dry run] Sample bugs:")
        for b in bugs_to_process[:3]:
            bug_dir = find_bug_dir(b["id"], b.get("source", ""))
            has_patch = bug_dir and (bug_dir / "patch.diff").exists()
            log(f"  {b['id']} ({b.get('source')}): patch={has_patch}")
        return
    
    # Process
    results = existing_results.copy()
    session = requests.Session()
    
    stats = {
        "total": len(existing_results),
        "success": sum(1 for r in existing_results if r.get("analysis")),
        "errors": sum(1 for r in existing_results if r.get("error")),
    }
    
    for bug in tqdm(bugs_to_process, desc="Analyzing"):
        r = analyze_bug(bug, template, session)
        results.append(r)
        stats["total"] += 1
        
        if r.get("analysis"):
            stats["success"] += 1
            # Save individual YAML
            yaml_path = args.output_dir / f"{r['bug_id']}.yml"
            with open(yaml_path, "w") as f:
                yaml.dump(r["analysis"], f, default_flow_style=False, allow_unicode=True)
        else:
            stats["errors"] += 1
        
        # Periodic save
        if stats["total"] % 25 == 0:
            _save_summary(summary_path, results, stats)
            log(f"Progress: {stats['total']}/{len(bugs)} (success: {stats['success']})")
    
    _save_summary(summary_path, results, stats)
    
    log("=" * 60)
    log(f"Analysis complete!")
    log(f"  Total: {stats['total']}")
    log(f"  Success: {stats['success']}")
    log(f"  Errors: {stats['errors']}")
    log(f"Results saved to: {args.output_dir}")


def _save_summary(path: Path, results: List[Dict], stats: Dict):
    with open(path, "w") as f:
        json.dump({"stats": stats, "results": results}, f, indent=2, ensure_ascii=False)


if __name__ == "__main__":
    main()
