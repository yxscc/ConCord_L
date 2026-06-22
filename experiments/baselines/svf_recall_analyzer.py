#!/usr/bin/env python3
"""
LLM-based Recall Analyzer for SVF (Saber + MTA) Detection Results.
Evaluates both UAF/leak bugs (Saber) and race bugs (MTA).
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
SVF_FINDINGS_PATH = Path("/home/ConCord/experiments/baselines/svf/svf_findings.json")
OUTPUT_DIR = Path("/home/ConCord/experiments/baselines/svf")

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

R9_MODULES = {
    "sound/core", "drivers/usb/misc", "net/tipc", "net/xfrm",
    "net/sctp", "net/l2tp", "net/core", "drivers_net_root",
}

SYSTEM_PROMPT = """You are an expert in Linux kernel concurrency bugs and static analysis.

Your task is to determine if any of the given SVF static analysis findings could detect a specific known bug.

SVF includes two analyzers:
- Saber: detects memory leaks, double-free, and use-after-free via SVFG slicing
- MTA: detects data races via thread-aware analysis

A finding "matches" a bug if:
1. The finding's location (file) overlaps with the bug's fix location
2. The finding's type relates to the bug's root cause (e.g., leak finding for leak bug, race finding for race bug)
3. The semantic pattern described matches the bug's behavior

Be conservative: only mark a match if the finding clearly relates to this specific bug."""

USER_PROMPT_TEMPLATE = """Analyze whether any SVF findings match this known bug.

=== KNOWN BUG ===
Bug ID: {bug_id}
Title: {title}
Crash Type: {crash_type}
Fix Files: {fix_files}
Crash Function: {crash_function}

Patch Summary:
{patch_summary}
=== END BUG ===

=== SVF FINDINGS ({num_findings} findings in this module) ===
{findings_text}
=== END FINDINGS ===

Instructions:
1. Summarize the bug in one sentence
2. Determine bug type (UAF, race, deadlock, leak, etc.)
3. For each SVF finding, check if it could detect this bug:
   - File match: finding should be in same file as bug's fix
   - Type match: finding type should relate to bug type
   - Semantic match: the pattern should correspond to the bug
4. Be conservative but not overly strict

Output JSON:
{{
  "matched": true/false,
  "matched_finding_ids": [list of finding IDs],
  "confidence": "high/medium/low",
  "bug_summary": "One sentence",
  "is_concurrency_bug": true/false,
  "bug_type": "race/deadlock/uaf/leak/other",
  "miss_reason": "If not matched: 'no_findings_in_module' | 'findings_in_wrong_file' | 'different_bug_type' | 'not_detectable_by_svf'",
  "analysis": "Brief explanation"
}}

CRITICAL: Output ONLY valid JSON. All strings on single lines. No text before/after."""


def log(msg, level="INFO"):
    ts = time.strftime("%H:%M:%S")
    print(f"[{ts}] [{level}] {msg}", flush=True)


def format_svf_findings(findings: List[Dict]) -> str:
    if not findings:
        return "(No SVF findings in this module)"
    lines = []
    for f in findings:
        ftype = f.get("type", "Unknown")
        src = f.get("source", "unknown")
        if "source_file" in f:
            lines.append(f"[{f['id']}] {ftype} ({src}):")
            lines.append(f"     Source: {f['source_file']}:{f.get('source_line', '?')}")
            lines.append(f"     Sink:   {f['sink_file']}:{f.get('sink_line', '?')}")
        else:
            lines.append(f"[{f['id']}] {ftype} ({src}): {f.get('file', '?')}:{f.get('line', '?')}")
            if f.get("subtype"):
                lines.append(f"     Subtype: {f['subtype']}")
        lines.append("")
    return "\n".join(lines)


def analyze_bug(bug_info: Dict, findings: List[Dict], session: requests.Session) -> Dict:
    time.sleep(RATE_DELAY)

    fix_files_str = ", ".join(bug_info.get("fix_files", [])) or "Unknown"

    user_prompt = USER_PROMPT_TEMPLATE.format(
        bug_id=bug_info["bug_id"],
        title=bug_info["title"],
        crash_type=bug_info.get("crash_type", "Unknown"),
        fix_files=fix_files_str,
        crash_function=bug_info.get("crash_function", "Unknown"),
        patch_summary=bug_info.get("patch_summary", "Not available")[:2000],
        num_findings=len(findings),
        findings_text=format_svf_findings(findings),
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
        "is_concurrency_bug": None,
        "bug_type": "",
        "miss_reason": "",
        "analysis": "",
        "error": None,
    }

    if not findings:
        result["analysis"] = "No SVF findings in this module"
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
                "is_concurrency_bug": analysis.get("is_concurrency_bug", None),
                "bug_type": analysis.get("bug_type", ""),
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
    log("Loading SVF findings...")
    if not SVF_FINDINGS_PATH.exists():
        log("svf_findings.json not found. Run extract_svf_warnings.py first.", "ERROR")
        sys.exit(1)

    svf_data = json.load(open(SVF_FINDINGS_PATH))

    log("Loading module config...")
    module_configs = json.load(open(MODULE_CONFIG_PATH))

    all_results = []
    total_bugs = 0
    total_matched = 0
    session = requests.Session()

    for mc in module_configs:
        mod_name = mc["module"]
        if mod_name not in R9_MODULES:
            continue

        svf_key = MODULE_MAP.get(mod_name, mod_name.replace("/", "_"))
        svf_mod = svf_data.get(svf_key, {})
        findings = svf_mod.get("findings", [])

        bug_ids = list(mc.get("bug_ids", []))
        excluded = mc.get("excluded_bugs", {})
        excluded_ids = set()
        for reason_key in ["ext_fix", "not_concurrency"]:
            excluded_ids.update(excluded.get(reason_key, []))

        active_bugs = [b for b in bug_ids if b not in excluded_ids]

        log(f"\n{'='*60}")
        log(f"Module: {mod_name} | Bugs: {len(active_bugs)} | SVF findings: {len(findings)}")

        for bug_id in tqdm(active_bugs, desc=mod_name, leave=False):
            bug_info = load_bug_info(bug_id)
            if not bug_info:
                log(f"  Skip {bug_id}: no report found", "WARN")
                continue

            total_bugs += 1
            result = analyze_bug(bug_info, findings, session)
            all_results.append({"module": mod_name, **result})

            if result["matched"]:
                total_matched += 1
                log(f"  MATCHED: {bug_id} -> findings {result['matched_finding_ids']}")
            else:
                reason = result.get("miss_reason", "unknown")
                log(f"  MISS: {bug_id} ({reason})")

    log(f"\n{'='*60}")
    log(f"SVF Recall Analysis Complete")
    log(f"Total bugs evaluated: {total_bugs}")
    log(f"Matched: {total_matched}")
    if total_bugs > 0:
        log(f"Recall: {total_matched}/{total_bugs} = {total_matched/total_bugs*100:.1f}%")

    output = {
        "tool": "SVF (Saber + MTA)",
        "total_bugs": total_bugs,
        "matched": total_matched,
        "recall_rate": total_matched / total_bugs if total_bugs > 0 else 0,
        "bug_results": all_results,
    }

    output_path = OUTPUT_DIR / "svf_recall_analysis.json"
    with open(output_path, "w") as f:
        json.dump(output, f, indent=2)
    log(f"Saved to {output_path}")


if __name__ == "__main__":
    main()
