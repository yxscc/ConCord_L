#!/usr/bin/env python3
"""
LLM-based Recall Analyzer for ConCord Detection Results

For each bug in the dataset, ask LLM to determine if any detection finding matches it.
This reverses the typical matching direction: instead of asking "which bug does this finding match",
we ask "does any finding detect this specific bug".

Usage:
    python llm_recall_analyzer.py \
        --report results/module_eval_20260311_234636/net_core/report.json \
        --module net/core \
        --output results/module_eval_20260311_234636/net_core/llm_recall_analysis.json

    python llm_recall_analyzer.py \
        --config experiments/evaluation/configs/paper_8module_eligible_config.json \
        --results-dir experiments/evaluation/results/eval_paper_8module_eligible_YYYYMMDD \
        --output experiments/evaluation/results/eval_paper_8module_eligible_YYYYMMDD/llm_recall_analysis.json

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
from pathlib import Path
from typing import Dict, List, Optional, Any

import requests
from tqdm import tqdm

# --- Configuration ---
# 直接使用指定的 API Key
API_KEY = "sk-AYyKhHyEzpzYEDdIQgQxQoWi7Fpg7B98b9YrP8IhzD6JNvzw"
API_URL = os.environ.get("API_URL", "https://jeniya.cn/v1/chat/completions")
MODEL_NAME = os.environ.get("MODEL_NAME", "claude-opus-4-6")

RETRY_COUNT = 3
RETRY_DELAY = 5.0
RATE_DELAY = 1.0

BUG_REPORTS_DIR = Path("/home/ConCord/concurrency_bug_reports/syzbot")

# Pattern descriptions for LLM understanding
PATTERN_DESCRIPTIONS = {
    "TimerCallbackVsFree": "Timer/RCU callback may execute concurrently with object free, causing use-after-free",
    "TimerThenFree": "Object freed while timer is still pending, timer callback will access freed memory",
    "RCUTraverseWithoutLock": "RCU-protected data traversed without proper rcu_read_lock protection",
    "CallRcuThenKfree": "call_rcu() followed by kfree() without waiting for grace period, causing UAF",
    "SleepingAllocInRCU": "Sleeping allocation (GFP_KERNEL) called inside RCU read-side critical section",
    "NestedMutexMissingSubclass": "Nested mutex/lock acquisition without proper subclass annotation, may cause false deadlock warning or real deadlock",
    "LockSockBHMismatch": "lock_sock() used in BH context or mixed with BH-unsafe unlock, causing deadlock",
    "BHContextPlainUnlock": "Plain spin_unlock used where spin_unlock_bh is required, breaking BH safety",
    "BHSpinUnlockMismatch": "Mismatched spin_lock_bh/spin_unlock pair, BH not properly re-enabled",
    "LockOrderViolation": "Locks acquired in inconsistent order across different code paths, causing deadlock",
    "MissingRCUProtection": "RCU-protected pointer accessed without rcu_dereference or outside RCU critical section",
}
MODULE_CONFIG_PATH = Path("/home/ConCord/experiments/evaluation/module_eval_config.json")


def log(msg: str, level: str = "INFO"):
    ts = time.strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{ts}] [{level}] {msg}", flush=True)


# ---------------------------------------------------------------------------
# Data Loading
# ---------------------------------------------------------------------------

def load_module_config(module: str, config_path: Path = MODULE_CONFIG_PATH) -> Dict:
    """Load module configuration including expected bug IDs."""
    with open(config_path) as f:
        configs = json.load(f)
    for cfg in configs:
        if cfg["module"] == module:
            return cfg
    raise ValueError(f"Module {module} not found in config")


def load_bug_info(bug_id: str) -> Dict:
    """Load bug information from summary.md and patch.diff."""
    bug_dir = BUG_REPORTS_DIR / bug_id
    info = {
        "bug_id": bug_id,
        "title": "",
        "crash_type": "",
        "fix_locations": [],  # List of (file, line) tuples
        "fix_files": [],      # List of file names for filtering
        "patch_summary": "",
    }
    
    # Load summary.md
    summary_path = bug_dir / "summary.md"
    if summary_path.exists():
        try:
            content = summary_path.read_text()
            
            # Extract title
            title_match = re.search(r'^## Title\s*\n(.+)', content, re.MULTILINE)
            if title_match:
                info["title"] = title_match.group(1).strip()
            
            # Extract crash type
            crash_match = re.search(r'\*\*Crash Type\*\*:\s*(\w+)', content)
            if crash_match:
                info["crash_type"] = crash_match.group(1)
            
            # Extract fix locations (support multiple module paths)
            # Format in summary.md: (drivers/net/veth.c:269) or drivers/net/veth.c:269
            locations = []
            
            # Pattern 1: Match paths with various prefixes
            # Captures: (path, filename, line)
            path_patterns = [
                r'(?:net/core)/(\w+\.c):(\d+)',
                r'(?:drivers/net)/(\w+\.c):(\d+)',
                r'(?:net/ipv4)/(\w+\.c):(\d+)',
                r'(?:net/ipv6)/(\w+\.c):(\d+)',
                r'(?:kernel/bpf)/(\w+\.c):(\d+)',
                r'(?:drivers_net)/(\w+\.c):(\d+)',
            ]
            for pattern in path_patterns:
                matches = re.findall(pattern, content)
                locations.extend(matches)
            
            info["fix_locations"] = list(set(locations))[:10]
            info["fix_files"] = list(set([loc[0] for loc in locations]))
        except Exception as e:
            log(f"Error loading summary for {bug_id}: {e}", "WARN")
    
    # Load patch.diff (extract key changes)
    patch_path = bug_dir / "patch.diff"
    if patch_path.exists():
        try:
            patch_content = patch_path.read_text(errors="replace")
            
            # Extract commit message
            lines = patch_content.splitlines()
            commit_msg = []
            in_msg = False
            for line in lines[:50]:
                if line.startswith("Subject:"):
                    in_msg = True
                    commit_msg.append(line)
                elif in_msg:
                    if line.startswith("diff ") or line.startswith("---"):
                        break
                    commit_msg.append(line)
            
            # Extract key diff lines (added/removed)
            diff_lines = []
            for line in lines:
                if line.startswith("+") and not line.startswith("+++"):
                    diff_lines.append(line[:100])
                elif line.startswith("-") and not line.startswith("---"):
                    diff_lines.append(line[:100])
                if len(diff_lines) > 30:
                    break
            
            info["patch_summary"] = "\n".join(commit_msg[:10]) + "\n\nKey changes:\n" + "\n".join(diff_lines[:20])
        except Exception as e:
            log(f"Error loading patch for {bug_id}: {e}", "WARN")
    
    return info


def load_findings(report_path: Path) -> List[Dict]:
    """Load and simplify detection findings with detailed statement info."""
    with open(report_path) as f:
        report = json.load(f)
    
    findings = []
    for i, bug in enumerate(report.get("bugs", [])):
        # Extract source/sink statements from llm_prompt if available
        source_stmt = ""
        sink_stmt = ""
        llm_prompt = bug.get("extra", {}).get("llm_prompt", "")
        if llm_prompt:
            # Parse "Source statement: core/sock:1689 __sk_destruct(? *)"
            source_match = re.search(r'Source statement:\s*\S+\s+(.+?)(?:\n|$)', llm_prompt)
            if source_match:
                source_stmt = source_match.group(1).strip()
            sink_match = re.search(r'Sink statement:\s*\S+\s+(.+?)(?:\n|$)', llm_prompt)
            if sink_match:
                sink_stmt = sink_match.group(1).strip()
        
        # Extract predicate info
        predicate = bug.get("predicate", "")
        
        # Normalize file name (core/sock -> sock.c)
        source_file = bug["extra"]["source"]["file"]
        sink_file = bug["extra"]["sink"]["file"]
        # Convert "core/sock" to "sock" for matching
        source_file_base = source_file.split("/")[-1] if "/" in source_file else source_file
        sink_file_base = sink_file.split("/")[-1] if "/" in sink_file else sink_file
        
        finding = {
            "id": i + 1,
            "pattern": bug.get("pattern", ""),
            "predicate": predicate,
            "source_file": source_file,
            "source_file_base": source_file_base,  # For matching: "sock"
            "source_line": bug["extra"]["source"]["line"],
            "source_stmt": source_stmt,
            "sink_file": sink_file,
            "sink_file_base": sink_file_base,
            "sink_line": bug["extra"]["sink"]["line"],
            "sink_stmt": sink_stmt,
        }
        findings.append(finding)
    
    return findings


def filter_findings_by_files(findings: List[Dict], bug_files: List[str]) -> List[Dict]:
    """Filter findings to only those touching files related to the bug."""
    if not bug_files:
        return findings
    
    # Normalize bug files: "sock.c" -> "sock"
    bug_file_bases = set()
    for f in bug_files:
        base = f.replace(".c", "").replace(".h", "")
        bug_file_bases.add(base)
    
    filtered = []
    for f in findings:
        # Check if source or sink file matches any bug file
        if f["source_file_base"] in bug_file_bases or f["sink_file_base"] in bug_file_bases:
            filtered.append(f)
    
    return filtered


def fix_json_string_newlines(content: str) -> str:
    """Fix unescaped newlines inside JSON string values."""
    result = []
    in_string = False
    escape_next = False
    
    for char in content:
        if escape_next:
            result.append(char)
            escape_next = False
            continue
        
        if char == '\\':
            escape_next = True
            result.append(char)
            continue
        
        if char == '"':
            in_string = not in_string
            result.append(char)
            continue
        
        if in_string and char in '\n\r':
            # Escape newlines inside strings
            result.append('\\n' if char == '\n' else '\\r')
        else:
            result.append(char)
    
    return ''.join(result)


def extract_fields_via_regex(content: str, parse_error: str) -> Dict:
    """Extract key fields from malformed JSON using regex."""
    analysis = {}
    
    # Extract boolean matched field
    matched_match = re.search(r'"matched"\s*:\s*(true|false)', content, re.IGNORECASE)
    if matched_match:
        analysis["matched"] = matched_match.group(1).lower() == "true"
    else:
        analysis["matched"] = False
    
    # Extract matched_finding_ids array
    ids_match = re.search(r'"matched_finding_ids"\s*:\s*\[([^\]]*)\]', content)
    if ids_match:
        ids_str = ids_match.group(1)
        analysis["matched_finding_ids"] = [int(x) for x in re.findall(r'\d+', ids_str)]
    else:
        analysis["matched_finding_ids"] = []
    
    # Extract confidence
    conf_match = re.search(r'"confidence"\s*:\s*"(high|medium|low)"', content, re.IGNORECASE)
    analysis["confidence"] = conf_match.group(1).lower() if conf_match else "low"
    
    # Extract is_concurrency_bug
    conc_match = re.search(r'"is_concurrency_bug"\s*:\s*(true|false)', content, re.IGNORECASE)
    if conc_match:
        analysis["is_concurrency_bug"] = conc_match.group(1).lower() == "true"
    else:
        analysis["is_concurrency_bug"] = None
    
    # Extract bug_type
    type_match = re.search(r'"bug_type"\s*:\s*"([^"]+)"', content)
    analysis["bug_type"] = type_match.group(1) if type_match else ""
    
    # Extract miss_reason
    miss_match = re.search(r'"miss_reason"\s*:\s*"([^"]*)"', content)
    analysis["miss_reason"] = miss_match.group(1) if miss_match else ""
    
    # Extract bug_summary - handle potential escaped quotes
    summary_match = re.search(r'"bug_summary"\s*:\s*"((?:[^"\\]|\\.){0,500})', content)
    if summary_match:
        analysis["bug_summary"] = summary_match.group(1).replace('\\n', ' ').replace('\\"', '"')
    else:
        analysis["bug_summary"] = ""
    
    # Extract bug_root_cause
    cause_match = re.search(r'"bug_root_cause"\s*:\s*"((?:[^"\\]|\\.){0,300})', content)
    if cause_match:
        analysis["bug_root_cause"] = cause_match.group(1).replace('\\n', ' ').replace('\\"', '"')
    else:
        analysis["bug_root_cause"] = ""
    
    # Extract analysis field
    analysis_match = re.search(r'"analysis"\s*:\s*"((?:[^"\\]|\\.){0,1000})', content)
    if analysis_match:
        extracted_analysis = analysis_match.group(1).replace('\\n', ' ').replace('\\"', '"')
        analysis["analysis"] = f"{extracted_analysis} (parsed via regex)"
    else:
        analysis["analysis"] = f"(Extracted via regex fallback: {parse_error})"
    
    # Extract suggested_pattern
    pattern_match = re.search(r'"suggested_pattern"\s*:\s*"([^"]*)"', content)
    if pattern_match:
        analysis["suggested_pattern"] = pattern_match.group(1)
    else:
        null_match = re.search(r'"suggested_pattern"\s*:\s*null', content, re.IGNORECASE)
        analysis["suggested_pattern"] = None
    
    return analysis


def format_findings_for_prompt(findings: List[Dict]) -> str:
    """Format findings into a detailed string for the prompt."""
    if not findings:
        return "(No findings in related files)"
    
    lines = []
    for f in findings:
        pattern = f['pattern']
        pattern_desc = PATTERN_DESCRIPTIONS.get(pattern, "Unknown pattern type")
        
        lines.append(f"[{f['id']}] Pattern: {pattern}")
        lines.append(f"     Meaning: {pattern_desc}")
        lines.append(f"     Predicate: {f['predicate']}")
        source_desc = f"{f['source_file']}:{f['source_line']}"
        if f['source_stmt']:
            source_desc += f" - {f['source_stmt']}"
        lines.append(f"     Source: {source_desc}")
        sink_desc = f"{f['sink_file']}:{f['sink_line']}"
        if f['sink_stmt']:
            sink_desc += f" - {f['sink_stmt']}"
        lines.append(f"     Sink: {sink_desc}")
        lines.append("")
    
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# LLM Analysis
# ---------------------------------------------------------------------------

def fix_json_string_newlines(content: str) -> str:
    """Fix unescaped newlines inside JSON string values."""
    result = []
    in_string = False
    escape_next = False
    
    for char in content:
        if escape_next:
            result.append(char)
            escape_next = False
            continue
        
        if char == '\\':
            result.append(char)
            escape_next = True
            continue
        
        if char == '"':
            in_string = not in_string
            result.append(char)
            continue
        
        if in_string and char == '\n':
            # Escape the newline inside string
            result.append('\\n')
        elif in_string and char == '\r':
            result.append('\\r')
        elif in_string and char == '\t':
            result.append('\\t')
        else:
            result.append(char)
    
    return ''.join(result)


def extract_fields_via_regex(content: str, parse_error: str) -> Dict:
    """Extract key fields from malformed JSON using regex."""
    analysis = {}
    
    # Normalize content for easier regex matching
    # Replace newlines with spaces for pattern matching
    flat_content = content.replace('\n', ' ').replace('\r', ' ')
    
    # Extract boolean matched field
    matched_match = re.search(r'"matched"\s*:\s*(true|false)', flat_content, re.IGNORECASE)
    if matched_match:
        analysis["matched"] = matched_match.group(1).lower() == "true"
    else:
        analysis["matched"] = False
    
    # Extract matched_finding_ids array
    ids_match = re.search(r'"matched_finding_ids"\s*:\s*\[([^\]]*)\]', flat_content)
    if ids_match:
        ids_str = ids_match.group(1)
        analysis["matched_finding_ids"] = [int(x) for x in re.findall(r'\d+', ids_str)]
    else:
        analysis["matched_finding_ids"] = []
    
    # Extract confidence
    conf_match = re.search(r'"confidence"\s*:\s*"(high|medium|low)"', flat_content, re.IGNORECASE)
    analysis["confidence"] = conf_match.group(1).lower() if conf_match else "low"
    
    # Extract is_concurrency_bug
    conc_match = re.search(r'"is_concurrency_bug"\s*:\s*(true|false)', flat_content, re.IGNORECASE)
    if conc_match:
        analysis["is_concurrency_bug"] = conc_match.group(1).lower() == "true"
    else:
        analysis["is_concurrency_bug"] = None
    
    # Extract bug_type
    type_match = re.search(r'"bug_type"\s*:\s*"([^"]+)"', flat_content)
    analysis["bug_type"] = type_match.group(1) if type_match else ""
    
    # Extract miss_reason
    miss_match = re.search(r'"miss_reason"\s*:\s*"([^"]*)"', flat_content)
    analysis["miss_reason"] = miss_match.group(1) if miss_match else ""
    
    # Extract string fields more robustly - handle escaped quotes
    # For bug_summary, look for the field and capture until next field or end
    summary_match = re.search(
        r'"bug_summary"\s*:\s*"((?:[^"\\]|\\.)*)(?:"|$)', 
        flat_content
    )
    if summary_match:
        # Unescape the captured string
        analysis["bug_summary"] = summary_match.group(1).replace('\\n', ' ').replace('\\"', '"')[:500]
    else:
        analysis["bug_summary"] = ""
    
    # Extract bug_root_cause
    cause_match = re.search(
        r'"bug_root_cause"\s*:\s*"((?:[^"\\]|\\.)*)(?:"|$)', 
        flat_content
    )
    if cause_match:
        analysis["bug_root_cause"] = cause_match.group(1).replace('\\n', ' ').replace('\\"', '"')[:300]
    else:
        analysis["bug_root_cause"] = ""
    
    # Extract analysis field
    analysis_match = re.search(
        r'"analysis"\s*:\s*"((?:[^"\\]|\\.)*)(?:"|$)', 
        flat_content
    )
    if analysis_match:
        extracted_analysis = analysis_match.group(1).replace('\\n', ' ').replace('\\"', '"')[:1000]
        analysis["analysis"] = f"{extracted_analysis} (regex fallback: {parse_error})"
    else:
        analysis["analysis"] = f"(Extracted via regex fallback: {parse_error})"
    
    # Extract suggested_pattern
    pattern_match = re.search(r'"suggested_pattern"\s*:\s*"([^"]*)"', flat_content)
    if pattern_match:
        analysis["suggested_pattern"] = pattern_match.group(1) or None
    else:
        # Check for null value
        null_match = re.search(r'"suggested_pattern"\s*:\s*null', flat_content, re.IGNORECASE)
        analysis["suggested_pattern"] = None
    
    return analysis


SYSTEM_PROMPT = """You are an expert in Linux kernel concurrency bugs and static analysis.

Your task is to determine if any of the given static analysis findings could detect a specific known bug.

A finding "matches" a bug if:
1. The finding's location (file and approximate line range) overlaps with the bug's crash/fix location
2. The finding's pattern type is semantically related to the bug's root cause
3. The concurrent access pattern described by the finding corresponds to the bug's behavior

Be conservative: only mark a match if there's strong evidence the finding would catch this specific bug.
"""

USER_PROMPT_TEMPLATE = """Analyze whether any of the detection findings match this known bug.

=== KNOWN BUG ===
Bug ID: {bug_id}
Title: {title}
Crash Type: {crash_type}
Fix Locations in net/core: {fix_locations}

Patch Summary:
{patch_summary}
=== END BUG ===

=== DETECTION FINDINGS (filtered to related files, {num_findings} findings) ===
{findings_text}
=== END FINDINGS ===

Instructions:
1. First summarize the bug in one sentence
2. Determine if this is a concurrency bug (race, deadlock, atomicity, ordering) or not
3. For each finding, check if it could detect this specific bug:
   - Location match: source/sink should be at or near (within ~100 lines) the bug's fix location
   - Semantic match: the pattern's meaning should relate to the bug's root cause
4. Be CONSERVATIVE: only mark a match if there's strong evidence

Output your analysis in this exact JSON format:
{{
  "matched": true/false,
  "matched_finding_ids": [list of finding IDs that match, empty if none],
  "confidence": "high/medium/low",
  "bug_summary": "One sentence summary of what the bug is",
  "is_concurrency_bug": true/false,
  "bug_type": "race/deadlock/atomicity/ordering/uaf/memory_safety/logic/other",
  "bug_root_cause": "Brief description of the root cause",
  "miss_reason": "If not matched, explain why: 'not_concurrency_bug' | 'no_related_pattern' | 'pattern_exists_but_missed' | 'location_mismatch'",
  "suggested_pattern": "If not matched and is a concurrency bug, what pattern would be needed to detect it? Otherwise null",
  "analysis": "Detailed explanation"
}}

CRITICAL JSON FORMATTING RULES:
- Output ONLY valid JSON, no other text before or after
- All string values must be on a SINGLE LINE (no literal newlines inside strings)
- Use spaces instead of newlines within string values
- Escape any special characters: use \\" for quotes, \\\\ for backslashes
- Keep each string value concise (under 200 characters if possible)"""


def analyze_bug_recall(
    bug_info: Dict,
    all_findings: List[Dict],
    session: requests.Session
) -> Dict:
    """Ask LLM if any finding matches this bug."""
    time.sleep(RATE_DELAY)
    
    # Filter findings to only those in related files
    related_findings = filter_findings_by_files(all_findings, bug_info["fix_files"])
    
    # Format fix locations
    fix_locs_str = ", ".join([f"{f}:{l}" for f, l in bug_info["fix_locations"][:5]]) or "None found"
    
    # Build prompt
    user_prompt = USER_PROMPT_TEMPLATE.format(
        bug_id=bug_info["bug_id"],
        title=bug_info["title"],
        crash_type=bug_info["crash_type"],
        fix_locations=fix_locs_str,
        patch_summary=bug_info["patch_summary"][:2000] or "Not available",
        num_findings=len(related_findings),
        findings_text=format_findings_for_prompt(related_findings),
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
        "max_tokens": 500,
    }
    
    result = {
        "bug_id": bug_info["bug_id"],
        "title": bug_info["title"],
        "fix_files": bug_info["fix_files"],
        "num_related_findings": len(related_findings),
        "matched": False,
        "matched_finding_ids": [],
        "confidence": "low",
        "bug_summary": "",
        "is_concurrency_bug": None,
        "bug_type": "",
        "bug_root_cause": "",
        "miss_reason": "",
        "suggested_pattern": None,
        "analysis": "",
        "error": None,
    }
    
    # If no related findings, skip LLM call
    if not related_findings:
        result["analysis"] = "No detection findings in the bug's related files"
        return result
    
    for attempt in range(RETRY_COUNT):
        try:
            resp = session.post(API_URL, headers=headers, json=payload, timeout=120)
            
            if resp.status_code == 429:
                wait = 30 * (2 ** attempt)
                log(f"{bug_info['bug_id']}: Rate limited, waiting {wait}s", "WARN")
                time.sleep(wait)
                continue
            
            resp.raise_for_status()
            
            content = resp.json()["choices"][0]["message"]["content"].strip()
            
            # Remove markdown fences if present
            content = re.sub(r"```(?:json)?\s*", "", content)
            content = re.sub(r"\s*```", "", content)
            
            # Try to parse JSON response with fallback strategies
            analysis = None
            parse_error = None
            
            # Strategy 1: Direct parse
            try:
                analysis = json.loads(content)
            except json.JSONDecodeError as e:
                parse_error = str(e)
            
            # Strategy 2: Fix common issues - escape newlines in string values
            if analysis is None:
                try:
                    # More careful fix: escape newlines inside JSON string values
                    # Find strings and escape internal newlines
                    fixed = fix_json_string_newlines(content)
                    analysis = json.loads(fixed)
                    parse_error = None  # Successfully parsed
                except json.JSONDecodeError:
                    pass
            
            # Strategy 3: More aggressive - replace all newlines
            if analysis is None:
                try:
                    fixed = content.replace('\n', ' ').replace('\r', ' ')
                    fixed = re.sub(r' +', ' ', fixed)
                    analysis = json.loads(fixed)
                    parse_error = None
                except json.JSONDecodeError:
                    pass
            
            # Strategy 4: Extract just the key fields using regex
            if analysis is None:
                log(f"{bug_info['bug_id']}: Attempting regex extraction from malformed JSON", "WARN")
                analysis = extract_fields_via_regex(content, parse_error)
            
            result["matched"] = analysis.get("matched", False)
            result["matched_finding_ids"] = analysis.get("matched_finding_ids", [])
            result["confidence"] = analysis.get("confidence", "low")
            result["bug_summary"] = analysis.get("bug_summary", "")
            result["is_concurrency_bug"] = analysis.get("is_concurrency_bug", None)
            result["bug_type"] = analysis.get("bug_type", "")
            result["bug_root_cause"] = analysis.get("bug_root_cause", "")
            result["miss_reason"] = analysis.get("miss_reason", "")
            result["suggested_pattern"] = analysis.get("suggested_pattern", None)
            result["analysis"] = analysis.get("analysis", "")
            
            return result
            
        except requests.RequestException as e:
            log(f"{bug_info['bug_id']}: Request error (attempt {attempt+1}): {e}", "WARN")
            result["error"] = f"Request error: {e}"
            time.sleep(RETRY_DELAY * (attempt + 1))
        except Exception as e:
            log(f"{bug_info['bug_id']}: Unexpected error (attempt {attempt+1}): {e}", "WARN")
            result["error"] = f"Unexpected: {e}"
            break
    
    return result


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--report", type=Path, required=False,
                        help="Detection report JSON file (single module mode)")
    parser.add_argument("--module", type=str, action="append",
                        help="Module name (can be specified multiple times, e.g., --module net/core --module drivers/net_root)")
    parser.add_argument("--results-dir", type=Path,
                        help="Multi-target results directory (auto-discovers reports)")
    parser.add_argument("--output", type=Path, required=True,
                        help="Output JSON file path")
    parser.add_argument("--limit", type=int, default=0,
                        help="Max bugs to analyze per module (0=all)")
    parser.add_argument("--resume", action="store_true",
                        help="Resume from existing output")
    parser.add_argument("--dry-run", action="store_true",
                        help="Show what would be analyzed without calling LLM")
    parser.add_argument("--config", type=Path, default=MODULE_CONFIG_PATH,
                        help=f"Module config JSON file (default: {MODULE_CONFIG_PATH})")
    args = parser.parse_args()
    
    if not API_KEY and not args.dry_run:
        log("Missing API key. Set OPENAI_API_KEY or API_KEY environment variable.", "ERROR")
        sys.exit(1)
    
    # Collect modules and their reports
    modules_to_analyze = []
    
    if args.results_dir:
        # Auto-discover from multi-target results directory
        log(f"Scanning results directory: {args.results_dir}")
        for module_dir in args.results_dir.iterdir():
            if module_dir.is_dir():
                report_file = module_dir / "report.json"
                if report_file.exists():
                    # Convert directory name back to module name (drivers_net_root -> drivers/net_root)
                    module_name = module_dir.name.replace("_", "/", 1)  # Only first underscore
                    # Handle special cases like drivers_net_root
                    if module_dir.name == "drivers_net_root":
                        module_name = "drivers/net_root"
                    elif module_dir.name == "net_core":
                        module_name = "net/core"
                    modules_to_analyze.append({
                        "module": module_name,
                        "report": report_file,
                    })
        log(f"Found {len(modules_to_analyze)} modules in results directory")
    elif args.module and args.report:
        # Single module mode (backward compatible)
        modules_to_analyze.append({
            "module": args.module[0] if isinstance(args.module, list) else args.module,
            "report": args.report,
        })
    elif args.module:
        log("ERROR: --module requires --report or --results-dir", "ERROR")
        sys.exit(1)
    else:
        log("ERROR: Must specify --module with --report, or --results-dir", "ERROR")
        sys.exit(1)
    
    # Collect all bug IDs and findings across modules
    all_bug_ids = []
    all_findings = []
    module_bug_map = {}  # bug_id -> module
    
    for entry in modules_to_analyze:
        module = entry["module"]
        report_path = entry["report"]
        
        log(f"Loading module: {module}")
        try:
            module_cfg = load_module_config(module, args.config)
            bug_ids = module_cfg["bug_ids"]
            log(f"  {len(bug_ids)} bugs in dataset")
            
            for bid in bug_ids:
                if bid not in module_bug_map:
                    all_bug_ids.append(bid)
                    module_bug_map[bid] = module
            
            findings = load_findings(report_path)
            log(f"  {len(findings)} findings in report")
            
            # Tag findings with module
            for f in findings:
                f["_module"] = module
            all_findings.extend(findings)
            
        except Exception as e:
            log(f"  Error loading module {module}: {e}", "WARN")
    
    log(f"Total: {len(all_bug_ids)} bugs, {len(all_findings)} findings across {len(modules_to_analyze)} modules")
    
    # Use combined data
    bug_ids = all_bug_ids
    findings = all_findings
    
    if args.limit > 0:
        bug_ids = bug_ids[:args.limit]
        log(f"Limited to {len(bug_ids)} bugs")
    
    # Store module info for output
    modules_info = {
        "modules": [e["module"] for e in modules_to_analyze],
        "module_bug_map": module_bug_map,
    }
    
    # Resume support
    analyzed_ids = set()
    existing_results = []
    if args.resume and args.output.exists():
        try:
            with open(args.output) as f:
                existing = json.load(f)
            existing_results = existing.get("bug_results", [])
            analyzed_ids = {r["bug_id"] for r in existing_results}
            log(f"Resuming: {len(analyzed_ids)} already analyzed")
        except Exception as e:
            log(f"Failed to load existing results: {e}", "WARN")
    
    bugs_to_process = [bid for bid in bug_ids if bid not in analyzed_ids]
    log(f"Bugs to process: {len(bugs_to_process)}")
    
    # Dry run
    if args.dry_run:
        log("[Dry run] Sample bugs:")
        for bid in bugs_to_process[:5]:
            info = load_bug_info(bid)
            log(f"  {bid}: {info['title'][:60]}...")
            log(f"    Fix locations: {info['fix_locations'][:3]}")
        log(f"\nFindings summary ({len(findings)} total):")
        log(format_findings_for_prompt(findings[:10]))
        return
    
    # Process bugs
    results = existing_results.copy()
    session = requests.Session()
    
    stats = {
        "total_bugs": len(bug_ids),
        "analyzed": len(existing_results),
        "matched": sum(1 for r in existing_results if r.get("matched")),
        "errors": sum(1 for r in existing_results if r.get("error")),
    }
    
    for bug_id in tqdm(bugs_to_process, desc="Analyzing bugs"):
        bug_info = load_bug_info(bug_id)
        result = analyze_bug_recall(bug_info, findings, session)
        results.append(result)
        
        stats["analyzed"] += 1
        if result.get("matched"):
            stats["matched"] += 1
        if result.get("error"):
            stats["errors"] += 1
        
        # Periodic save
        if stats["analyzed"] % 10 == 0:
            save_results(args.output, results, findings, stats)
            log(f"Progress: {stats['analyzed']}/{len(bug_ids)} (matched: {stats['matched']})")
    
    # Final save
    save_results(args.output, results, findings, stats)
    
    # Generate summary
    log("=" * 60)
    log("Analysis Complete!")
    log(f"  Total bugs in dataset: {stats['total_bugs']}")
    log(f"  Bugs analyzed: {stats['analyzed']}")
    log(f"  Bugs matched by findings: {stats['matched']}")
    log(f"  Recall rate: {stats['matched'] / stats['total_bugs'] * 100:.1f}%")
    log(f"  Errors: {stats['errors']}")
    
    # Show which findings hit multiple bugs
    finding_hits = {}
    for r in results:
        if r.get("matched"):
            for fid in r.get("matched_finding_ids", []):
                if fid not in finding_hits:
                    finding_hits[fid] = []
                finding_hits[fid].append(r["bug_id"])
    
    if finding_hits:
        log("\nFindings with multiple bug matches:")
        for fid, bugs in sorted(finding_hits.items(), key=lambda x: -len(x[1])):
            if len(bugs) > 1:
                log(f"  Finding {fid}: {len(bugs)} bugs")
    
    log(f"\nResults saved to: {args.output}")


def save_results(output_path: Path, results: List[Dict], findings: List[Dict], stats: Dict):
    """Save results to JSON file."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    # Build finding coverage summary
    finding_coverage = {}
    for r in results:
        if r.get("matched"):
            for fid in r.get("matched_finding_ids", []):
                if fid not in finding_coverage:
                    finding_coverage[fid] = {
                        "finding_id": fid,
                        "matched_bugs": [],
                    }
                finding_coverage[fid]["matched_bugs"].append({
                    "bug_id": r["bug_id"],
                    "title": r["title"],
                    "confidence": r["confidence"],
                })
    
    output = {
        "analysis_date": time.strftime("%Y-%m-%d %H:%M:%S"),
        "stats": stats,
        "findings_summary": {
            "total_findings": len(findings),
            "findings_with_matches": len(finding_coverage),
            "finding_coverage": list(finding_coverage.values()),
        },
        "bug_results": results,
    }
    
    with open(output_path, "w") as f:
        json.dump(output, f, indent=2, ensure_ascii=False)


if __name__ == "__main__":
    main()
