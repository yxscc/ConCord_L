#!/usr/bin/env python3
"""Extract SVF Saber/MTA warnings from analysis logs into structured JSON format."""

import json
import os
import re
import sys

BASELINES_DIR = "/home/ConCord/experiments/baselines/svf"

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


def parse_saber_log(log_path):
    """Parse SVF Saber output log for leak/dfree/UAF warnings."""
    warnings = []
    if not os.path.exists(log_path):
        return warnings

    with open(log_path, "r", errors="replace") as f:
        content = f.read()

    bug_patterns = [
        (r"(NeverFree|PartialLeak)\s*.*?(?:Loc|loc|at)\s*[:=]\s*(\S+\.c):(\d+)", "MemoryLeak"),
        (r"(DoubleFree|DFree)\s*.*?(?:Loc|loc|at)\s*[:=]\s*(\S+\.c):(\d+)", "DoubleFree"),
        (r"(UseAfterFree|UAF)\s*.*?(?:Loc|loc|at)\s*[:=]\s*(\S+\.c):(\d+)", "UseAfterFree"),
        (r"(LeakBug)\s*.*?(?:Loc|loc|at)\s*[:=]\s*(\S+\.c):(\d+)", "MemoryLeak"),
    ]

    for pattern, bug_type in bug_patterns:
        for m in re.finditer(pattern, content, re.IGNORECASE):
            warnings.append({
                "type": bug_type,
                "subtype": m.group(1),
                "file": m.group(2).replace("targets/linux.git/", ""),
                "line": int(m.group(3)),
                "source": "saber",
            })

    slice_pattern = re.compile(
        r"Source\s*(?:Loc|Location)\s*[:=]\s*(\S+\.c)\s*[:;]\s*(\d+).*?"
        r"Sink\s*(?:Loc|Location)\s*[:=]\s*(\S+\.c)\s*[:;]\s*(\d+)",
        re.DOTALL | re.IGNORECASE,
    )
    for m in slice_pattern.finditer(content):
        warnings.append({
            "type": "SaberSlice",
            "source_file": m.group(1).replace("targets/linux.git/", ""),
            "source_line": int(m.group(2)),
            "sink_file": m.group(3).replace("targets/linux.git/", ""),
            "sink_line": int(m.group(4)),
            "source": "saber",
        })

    return warnings


def parse_mta_log(log_path):
    """Parse SVF MTA output log for race detection warnings."""
    warnings = []
    if not os.path.exists(log_path):
        return warnings

    with open(log_path, "r", errors="replace") as f:
        content = f.read()

    race_patterns = [
        r"(Race|DataRace|data-race)\s*.*?(?:Loc|loc|at)\s*[:=]\s*(\S+\.c):(\d+)",
        r"(Race|DataRace)\s*(?:between|at)\s*(\S+\.c)\s*[:;]\s*(\d+)",
    ]

    for pattern in race_patterns:
        for m in re.finditer(pattern, content, re.IGNORECASE):
            warnings.append({
                "type": "DataRace",
                "subtype": m.group(1),
                "file": m.group(2).replace("targets/linux.git/", ""),
                "line": int(m.group(3)),
                "source": "mta",
            })

    fork_join = {}
    fork_m = re.search(r"NumOfForkEdge\s+(\d+)", content)
    join_m = re.search(r"NumOfJoinEdge\s+(\d+)", content)
    if fork_m:
        fork_join["fork_edges"] = int(fork_m.group(1))
    if join_m:
        fork_join["join_edges"] = int(join_m.group(1))

    return warnings, fork_join


def deduplicate_warnings(warnings):
    seen = set()
    deduped = []
    for w in warnings:
        if "source_file" in w:
            key = (w["type"], w.get("source_file", ""), w.get("source_line", 0),
                   w.get("sink_file", ""), w.get("sink_line", 0))
        else:
            key = (w["type"], w.get("file", ""), w.get("line", 0))
        if key not in seen:
            seen.add(key)
            deduped.append(w)
    return deduped


def main():
    all_results = {}
    total_saber = 0
    total_mta = 0

    for mod_name, mod_path in sorted(MODULES.items()):
        saber_path = os.path.join(BASELINES_DIR, mod_name, "saber_output.log")
        mta_path = os.path.join(BASELINES_DIR, mod_name, "mta_output.log")

        saber_warnings = parse_saber_log(saber_path)
        mta_result = parse_mta_log(mta_path)
        mta_warnings = mta_result[0] if isinstance(mta_result, tuple) else mta_result
        fork_join = mta_result[1] if isinstance(mta_result, tuple) else {}

        all_warnings = saber_warnings + mta_warnings
        deduped = deduplicate_warnings(all_warnings)

        total_saber += len(saber_warnings)
        total_mta += len(mta_warnings)

        findings = []
        for i, w in enumerate(deduped, 1):
            finding = {"id": i, "tool": "SVF", **w}
            findings.append(finding)

        saber_time = "?"
        mta_time = "?"
        st_file = os.path.join(BASELINES_DIR, mod_name, "saber_time.txt")
        mt_file = os.path.join(BASELINES_DIR, mod_name, "mta_time.txt")
        if os.path.exists(st_file):
            saber_time = open(st_file).read().strip()
        if os.path.exists(mt_file):
            mta_time = open(mt_file).read().strip()

        all_results[mod_name] = {
            "module": mod_path,
            "module_name": mod_name,
            "tool": "SVF",
            "saber_warnings": len(saber_warnings),
            "mta_warnings": len(mta_warnings),
            "total_unique": len(deduped),
            "fork_join_info": fork_join,
            "saber_time": saber_time,
            "mta_time": mta_time,
            "findings": findings,
        }

        print(f"{mod_name}: saber={len(saber_warnings)}, mta={len(mta_warnings)}, "
              f"unique={len(deduped)} (saber:{saber_time}s, mta:{mta_time}s)")

    print(f"\nTotal: saber={total_saber}, mta={total_mta}")

    output_path = os.path.join(BASELINES_DIR, "svf_findings.json")
    with open(output_path, "w") as f:
        json.dump(all_results, f, indent=2)
    print(f"Saved to {output_path}")


if __name__ == "__main__":
    main()
