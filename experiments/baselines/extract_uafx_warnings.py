#!/usr/bin/env python3
"""Extract UAFX UAF warnings from analysis logs into structured JSON format."""

import json
import re
import os
import sys

BASELINES_DIR = "/home/ConCord/experiments/baselines/uafx"

MODULES = {
    "drivers_net_root": "drivers/net",
    "drivers_usb_misc": "drivers/usb/misc",
    "net_core": "net/core",
    "net_l2tp": "net/l2tp",
    "net_tipc": "net/tipc",
    "net_xfrm": "net/xfrm",
    "sound_core": "sound/core",
    "net_sctp": "net/sctp",
}

def parse_uafx_log(log_path):
    """Parse UAFX analysis log and extract UAF warnings."""
    warnings = []
    
    if not os.path.exists(log_path):
        return warnings
    
    with open(log_path, 'r', errors='replace') as f:
        for line in f:
            if '"warn_data"' not in line or '"UAFDetector"' not in line:
                continue
            
            try:
                start = line.index('{')
                json_str = line[start:]
                if json_str.endswith('\n'):
                    json_str = json_str.rstrip()
                
                data = json.loads(json_str)
                warn = data.get("warn_data", data)
                
                warning = {
                    "detector": warn.get("by", "UAFDetector"),
                    "hint": warn.get("hint", ""),
                    "free_site": extract_location(warn.get("loc0", {})),
                    "use_site": extract_location(warn.get("loc1", {})),
                }
                warnings.append(warning)
            except (json.JSONDecodeError, ValueError):
                continue
    
    return warnings

def extract_location(loc_data):
    """Extract file, line, function from UAFX location data."""
    result = {"file": "", "line": 0, "function": "", "context": []}
    
    if not loc_data:
        return result
    
    locs = loc_data.get("loc", [])
    if locs:
        first = locs[0]
        raw_file = first.get("at_file", "")
        result["file"] = raw_file.replace("targets/linux.git/", "")
        result["line"] = first.get("at_line", 0)
    
    result["function"] = loc_data.get("at_func", "")
    
    ctx = loc_data.get("ctx", [])
    for c in ctx:
        ctx_locs = c.get("loc", [])
        if ctx_locs:
            raw_file = ctx_locs[0].get("at_file", "")
            result["context"].append({
                "file": raw_file.replace("targets/linux.git/", ""),
                "line": ctx_locs[0].get("at_line", 0),
                "function": c.get("at_func", ""),
            })
    
    return result

def deduplicate_warnings(warnings):
    """Deduplicate by (free_file, free_line, use_file, use_func)."""
    seen = set()
    deduped = []
    for w in warnings:
        key = (
            w["free_site"]["file"],
            w["free_site"]["line"],
            w["free_site"]["function"],
            w["use_site"]["file"],
            w["use_site"]["function"],
        )
        if key not in seen:
            seen.add(key)
            deduped.append(w)
    return deduped

def format_for_recall(warnings, module_name, module_path):
    """Format warnings as findings compatible with LLM recall analyzer."""
    findings = []
    for i, w in enumerate(warnings, 1):
        free = w["free_site"]
        use = w["use_site"]
        
        desc = (
            f"UAF Warning #{i}: "
            f"Free at {free['file']}:{free['line']} in {free['function']}(), "
            f"Use at {use['file']}:{use['line']} in {use['function']}()"
        )
        
        ctx_lines = []
        for c in free.get("context", []):
            ctx_lines.append(f"  called from {c['function']}() at {c['file']}:{c['line']}")
        
        finding = {
            "id": i,
            "tool": "UAFX",
            "type": "UseAfterFree",
            "description": desc,
            "free_site": {
                "file": free["file"],
                "line": free["line"],
                "function": free["function"],
            },
            "use_site": {
                "file": use["file"],
                "line": use["line"],
                "function": use["function"],
            },
            "call_context": ctx_lines,
        }
        findings.append(finding)
    
    return {
        "module": module_path,
        "module_name": module_name,
        "tool": "UAFX",
        "total_warnings": len(warnings),
        "findings": findings,
    }

def main():
    all_results = {}
    total_raw = 0
    total_deduped = 0
    
    for mod_name, mod_path in sorted(MODULES.items()):
        log_path = os.path.join(BASELINES_DIR, mod_name, "uafx_analysis.log")
        
        raw_warnings = parse_uafx_log(log_path)
        deduped = deduplicate_warnings(raw_warnings)
        
        total_raw += len(raw_warnings)
        total_deduped += len(deduped)
        
        result = format_for_recall(deduped, mod_name, mod_path)
        all_results[mod_name] = result
        
        time_s = "?"
        time_file = os.path.join(BASELINES_DIR, mod_name, "analysis_time.txt")
        if os.path.exists(time_file):
            time_s = open(time_file).read().strip()
        
        print(f"{mod_name}: {len(raw_warnings)} raw -> {len(deduped)} unique UAF warnings (time: {time_s}s)")
    
    print(f"\nTotal: {total_raw} raw -> {total_deduped} unique UAF warnings")
    
    output_path = os.path.join(BASELINES_DIR, "uafx_findings.json")
    with open(output_path, 'w') as f:
        json.dump(all_results, f, indent=2)
    print(f"\nSaved to {output_path}")

if __name__ == "__main__":
    main()
