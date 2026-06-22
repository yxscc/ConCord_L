#!/usr/bin/env python3
"""
LLM-based Recall Analyzer for UAFX UAF Detection Results.
Only evaluates UAF-type bugs since UAFX is a UAF detector.
Reuses bug report loading from the main analyzer.
"""

import json
import os
import re
import sys
import time
from pathlib import Path
from typing import Dict, List, Optional

import requests
from tqdm import tqdm

sys.path.insert(0, "/home/ConCord/experiments/evaluation")
from llm_recall_analyzer import (
    load_bug_info, API_KEY, API_URL, MODEL_NAME,
    RETRY_COUNT, RETRY_DELAY, RATE_DELAY,
    fix_json_string_newlines, extract_fields_via_regex,
)

MODULE_CONFIG_PATH = Path("/home/ConCord/experiments/evaluation/module_eval_config.json")
UAFX_FINDINGS_PATH = Path("/home/ConCord/experiments/baselines/uafx/uafx_findings.json")
OUTPUT_DIR = Path("/home/ConCord/experiments/baselines/uafx")

# Module name mapping: config name -> UAFX dir name
MODULE_MAP = {
    "net/core": "net_core",
    "net/l2tp": "net_l2tp",
    "net/tipc": "net_tipc",
    "net/xfrm": "net_xfrm",
    "net/sctp": "net_sctp",
    "sound/core": "sound_core",
    "drivers/usb/misc": "drivers_usb_misc",
    "drivers_net_root": "drivers_net_root",
}

# UAF bug type keywords
UAF_KEYWORDS = ["UAF", "use-after-free", "slab-use-after-free", "KASAN"]

SYSTEM_PROMPT = """You are an expert in Linux kernel use-after-free (UAF) bugs and static analysis.

Your task is to determine if any of the given UAFX static analysis findings could detect a specific known UAF bug.

UAFX is a static UAF detector that works on LLVM bitcode. Each finding reports:
- A "free site": where memory is freed (kfree, etc.)
- A "use site": where freed memory is accessed after the free
- The functions involved in each

A finding "matches" a bug if:
1. The finding's free/use locations are in the same file(s) as the bug's fix/crash location
2. The finding's access pattern corresponds to the bug's UAF behavior
3. The functions mentioned in the finding relate to the bug's crash/fix functions

Be conservative: only mark a match if the finding clearly relates to this specific bug."""

USER_PROMPT_TEMPLATE = """Analyze whether any UAFX findings match this known UAF bug.

=== KNOWN BUG ===
Bug ID: {bug_id}
Title: {title}
Crash Type: {crash_type}
Fix Files: {fix_files}
Crash Function: {crash_function}

Patch Summary:
{patch_summary}
=== END BUG ===

=== UAFX FINDINGS ({num_findings} findings in this module) ===
{findings_text}
=== END FINDINGS ===

Instructions:
1. Summarize the bug in one sentence
2. Confirm this is a UAF/memory-safety bug
3. For each UAFX finding, check if it could detect this bug:
   - File match: free/use site should be in same file as bug's fix location
   - Function match: functions in finding should relate to bug's crash/fix functions
   - Semantic match: the free-then-use pattern should correspond to the bug
4. Be conservative but not overly strict

Output JSON:
{{
  "matched": true/false,
  "matched_finding_ids": [list of finding IDs],
  "confidence": "high/medium/low",
  "bug_summary": "One sentence",
  "is_uaf_bug": true/false,
  "miss_reason": "If not matched: 'no_findings_in_module' | 'findings_in_wrong_file' | 'different_uaf_pattern' | 'not_uaf_bug'",
  "analysis": "Brief explanation"
}}

CRITICAL: Output ONLY valid JSON. All strings on single lines. No text before/after."""


def log(msg, level="INFO"):
    ts = time.strftime("%H:%M:%S")
    print(f"[{ts}] [{level}] {msg}", flush=True)


def get_uaf_bugs(module_config: dict) -> List[str]:
    """Get bug IDs that are UAF type for a module."""
    bug_ids = module_config.get("bug_ids", [])
    type_dist = module_config.get("type_distribution", {})
    bug_details = module_config.get("bug_details", [])
    excluded = module_config.get("excluded_bugs", {})
    excluded_ids = set()
    for reason, ids in excluded.items():
        if isinstance(ids, list):
            excluded_ids.update(ids)

    if bug_details:
        uaf_ids = []
        for bd in bug_details:
            bid = bd.get("bug_id", "")
            btype = bd.get("bug_type", "")
            if btype in ("UAF", "DataRace") and "use-after-free" in bd.get("desc", "").lower():
                uaf_ids.append(bid)
            elif btype == "UAF":
                uaf_ids.append(bid)
        return [b for b in uaf_ids if b not in excluded_ids]

    if type_dist.get("UAF", 0) > 0 and type_dist.get("UAF", 0) == len(bug_ids):
        return [b for b in bug_ids if b not in excluded_ids]

    return [b for b in bug_ids if b not in excluded_ids]


def format_uafx_findings(findings: List[Dict]) -> str:
    if not findings:
        return "(No UAFX findings in this module)"
    lines = []
    for f in findings:
        free = f["free_site"]
        use = f["use_site"]
        lines.append(f"[{f['id']}] UAF Warning:")
        lines.append(f"     Free: {free['file']}:{free['line']} in {free['function']}()")
        lines.append(f"     Use:  {use['file']}:{use['line']} in {use['function']}()")
        ctx = f.get("call_context", [])
        if ctx:
            for c in ctx[:3]:
                lines.append(f"     Context: {c}")
        lines.append("")
    return "\n".join(lines)


def analyze_bug(bug_info: Dict, findings: List[Dict], session: requests.Session) -> Dict:
    """Ask LLM if any UAFX finding matches this bug."""
    time.sleep(RATE_DELAY)

    fix_files_str = ", ".join(bug_info.get("fix_files", [])) or "Unknown"

    user_prompt = USER_PROMPT_TEMPLATE.format(
        bug_id=bug_info["bug_id"],
        title=bug_info["title"],
        crash_type=bug_info.get("crash_type", "UAF"),
        fix_files=fix_files_str,
        crash_function=bug_info.get("crash_function", "Unknown"),
        patch_summary=bug_info.get("patch_summary", "Not available")[:2000],
        num_findings=len(findings),
        findings_text=format_uafx_findings(findings),
    )

    result = {
        "bug_id": bug_info["bug_id"],
        "title": bug_info["title"],
        "fix_files": bug_info.get("fix_files", []),
        "num_findings": len(findings),
        "matched": False,
        "matched_finding_ids": [],
        "confidence": "low",
        "bug_summary": "",
        "is_uaf_bug": None,
        "miss_reason": "",
        "analysis": "",
        "error": None,
    }

    if not findings:
        result["analysis"] = "No UAFX findings in this module"
        result["miss_reason"] = "no_findings_in_module"
        return result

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

    for attempt in range(RETRY_COUNT):
        try:
            resp = session.post(API_URL, headers=headers, json=payload, timeout=60)
            resp.raise_for_status()
            content = resp.json()["choices"][0]["message"]["content"].strip()
            content = content.strip("`").strip()
            if content.startswith("json"):
                content = content[4:].strip()

            try:
                fixed = fix_json_string_newlines(content)
                analysis = json.loads(fixed)
            except json.JSONDecodeError as e:
                analysis = extract_fields_via_regex(content, str(e))

            result.update({
                "matched": analysis.get("matched", False),
                "matched_finding_ids": analysis.get("matched_finding_ids", []),
                "confidence": analysis.get("confidence", "low"),
                "bug_summary": analysis.get("bug_summary", ""),
                "is_uaf_bug": analysis.get("is_uaf_bug", None),
                "miss_reason": analysis.get("miss_reason", ""),
                "analysis": analysis.get("analysis", ""),
            })
            return result

        except Exception as e:
            if attempt < RETRY_COUNT - 1:
                time.sleep(RETRY_DELAY)
            else:
                result["error"] = str(e)
                result["analysis"] = f"LLM call failed: {e}"
    return result


def main():
    log("Loading UAFX findings...")
    uafx_data = json.load(open(UAFX_FINDINGS_PATH))

    log("Loading module config...")
    module_configs = json.load(open(MODULE_CONFIG_PATH))

    r9_modules = {
        "sound/core", "drivers/usb/misc", "net/tipc", "net/xfrm",
        "net/sctp", "net/l2tp", "net/core", "drivers_net_root",
    }

    all_results = []
    total_uaf_bugs = 0
    total_matched = 0
    session = requests.Session()

    for mc in module_configs:
        mod_name = mc["module"]
        if mod_name not in r9_modules:
            continue

        uafx_key = MODULE_MAP.get(mod_name, mod_name.replace("/", "_"))
        uafx_mod = uafx_data.get(uafx_key, {})
        findings = uafx_mod.get("findings", [])

        bug_ids = [b for b in mc.get("bug_ids", [])]
        excluded = mc.get("excluded_bugs", {})
        excluded_ids = set()
        for reason_key in ["ext_fix", "not_concurrency"]:
            excluded_ids.update(excluded.get(reason_key, []))

        active_bugs = [b for b in bug_ids if b not in excluded_ids]

        log(f"\n{'='*60}")
        log(f"Module: {mod_name} | Bugs: {len(active_bugs)} | UAFX findings: {len(findings)}")

        for bug_id in tqdm(active_bugs, desc=mod_name, leave=False):
            bug_info = load_bug_info(bug_id)
            if not bug_info:
                log(f"  Skip {bug_id}: no report found", "WARN")
                continue

            crash_type = bug_info.get("crash_type", "").lower()
            title = bug_info.get("title", "").lower()
            is_likely_uaf = any(k in crash_type or k.lower() in title
                                for k in UAF_KEYWORDS)

            if not is_likely_uaf:
                continue

            total_uaf_bugs += 1
            result = analyze_bug(bug_info, findings, session)
            all_results.append({"module": mod_name, **result})

            if result["matched"]:
                total_matched += 1
                log(f"  MATCHED: {bug_id} -> findings {result['matched_finding_ids']}")
            else:
                reason = result.get("miss_reason", "unknown")
                log(f"  MISS: {bug_id} ({reason})")

    log(f"\n{'='*60}")
    log(f"UAFX Recall Analysis Complete")
    log(f"Total UAF bugs evaluated: {total_uaf_bugs}")
    log(f"Matched: {total_matched}")
    if total_uaf_bugs > 0:
        log(f"Recall (UAF only): {total_matched}/{total_uaf_bugs} = {total_matched/total_uaf_bugs*100:.1f}%")

    output = {
        "tool": "UAFX",
        "total_uaf_bugs": total_uaf_bugs,
        "matched": total_matched,
        "recall_rate": total_matched / total_uaf_bugs if total_uaf_bugs > 0 else 0,
        "bug_results": all_results,
    }

    output_path = OUTPUT_DIR / "uafx_recall_analysis.json"
    with open(output_path, 'w') as f:
        json.dump(output, f, indent=2)
    log(f"Saved to {output_path}")


if __name__ == "__main__":
    main()
