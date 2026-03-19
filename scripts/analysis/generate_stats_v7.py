#!/usr/bin/env python3
"""
Generate statistics from V7 analysis results.
Produces statistics for RQ1-RQ4.
"""

import os
import yaml
import json
from pathlib import Path
from collections import Counter, defaultdict
from typing import Dict, List, Any

RESULTS_DIR = Path("/home/ConCord/analysis_results_v7")
OUTPUT_FILE = Path("/home/ConCord/analysis_stats_v7.md")

def load_all_analyses() -> List[Dict]:
    """Load all YAML analysis files."""
    results = []
    for f in RESULTS_DIR.glob("*.yml"):
        if f.name == "analysis_summary.json":
            continue
        try:
            with open(f) as fp:
                data = yaml.safe_load(fp)
                if data:
                    results.append(data)
        except Exception as e:
            print(f"Error loading {f}: {e}")
    return results

def generate_stats(analyses: List[Dict]) -> str:
    """Generate markdown statistics report."""
    lines = []
    lines.append("# Concurrency Bug Analysis Statistics (V7)")
    lines.append(f"\n**Total Bugs Analyzed**: {len(analyses)}\n")
    
    # --- Overview by System ---
    lines.append("## Overview by System\n")
    system_counts = Counter(a.get("system", "Unknown") for a in analyses)
    lines.append("| System | Count | Percentage |")
    lines.append("|--------|-------|------------|")
    for sys, cnt in system_counts.most_common():
        pct = cnt / len(analyses) * 100
        lines.append(f"| {sys} | {cnt} | {pct:.1f}% |")
    
    # --- RQ1: Why Synchronization Fails ---
    lines.append("\n## RQ1: Why Synchronization Fails\n")
    
    # Violation Form
    lines.append("### Violation Form (Classic Taxonomy)\n")
    vf_counts = Counter(a.get("violation_form", "Unknown") for a in analyses)
    lines.append("| Violation Form | Count | Percentage |")
    lines.append("|----------------|-------|------------|")
    for vf, cnt in vf_counts.most_common():
        pct = cnt / len(analyses) * 100
        lines.append(f"| {vf} | {cnt} | {pct:.1f}% |")
    
    # Sync Error
    lines.append("\n### Sync Error (What Synchronization Was Missing/Wrong)\n")
    se_counts = Counter(a.get("sync_error", "Unknown") for a in analyses)
    lines.append("| Sync Error | Count | Percentage |")
    lines.append("|------------|-------|------------|")
    for se, cnt in se_counts.most_common():
        pct = cnt / len(analyses) * 100
        lines.append(f"| {se} | {cnt} | {pct:.1f}% |")
    
    # --- RQ2: Synchronization Primitives ---
    lines.append("\n## RQ2: Synchronization Primitives\n")
    
    # Primitive Category
    lines.append("### Primitive Category\n")
    pc_counts = Counter(a.get("primitive_category", "Unknown") for a in analyses)
    lines.append("| Category | Count | Percentage |")
    lines.append("|----------|-------|------------|")
    for pc, cnt in pc_counts.most_common():
        pct = cnt / len(analyses) * 100
        lines.append(f"| {pc} | {cnt} | {pct:.1f}% |")
    
    # Top Primitives
    lines.append("\n### Top 20 Sync Primitives Involved\n")
    all_primitives = []
    for a in analyses:
        prims = a.get("sync_primitives_involved", [])
        if isinstance(prims, list):
            all_primitives.extend(prims)
    prim_counts = Counter(all_primitives)
    lines.append("| Primitive | Count |")
    lines.append("|-----------|-------|")
    for prim, cnt in prim_counts.most_common(20):
        lines.append(f"| {prim} | {cnt} |")
    
    # --- RQ3: How Are Concurrency Bugs Fixed ---
    lines.append("\n## RQ3: How Are Concurrency Bugs Fixed\n")
    
    # Fix Strategy
    lines.append("### Fix Strategy\n")
    fs_counts = Counter(a.get("fix_strategy", "Unknown") for a in analyses)
    lines.append("| Fix Strategy | Count | Percentage |")
    lines.append("|--------------|-------|------------|")
    for fs, cnt in fs_counts.most_common():
        pct = cnt / len(analyses) * 100
        lines.append(f"| {fs} | {cnt} | {pct:.1f}% |")
    
    # --- RQ4: Cross-system & Temporal Patterns ---
    lines.append("\n## RQ4: Cross-system & Temporal Patterns\n")
    
    # Sync Error by System
    lines.append("### Sync Error Distribution by System\n")
    se_by_system = defaultdict(Counter)
    for a in analyses:
        sys = a.get("system", "Unknown")
        se = a.get("sync_error", "Unknown")
        se_by_system[sys][se] += 1
    
    all_se = sorted(set(a.get("sync_error", "Unknown") for a in analyses))
    header = "| System | " + " | ".join(all_se) + " |"
    sep = "|--------|" + "|".join(["-------"] * len(all_se)) + "|"
    lines.append(header)
    lines.append(sep)
    for sys in sorted(se_by_system.keys()):
        row = f"| {sys} |"
        for se in all_se:
            cnt = se_by_system[sys][se]
            row += f" {cnt} |"
        lines.append(row)
    
    # Fix Strategy by System
    lines.append("\n### Fix Strategy Distribution by System\n")
    fs_by_system = defaultdict(Counter)
    for a in analyses:
        sys = a.get("system", "Unknown")
        fs = a.get("fix_strategy", "Unknown")
        fs_by_system[sys][fs] += 1
    
    all_fs = sorted(set(a.get("fix_strategy", "Unknown") for a in analyses))
    header = "| System | " + " | ".join(all_fs) + " |"
    sep = "|--------|" + "|".join(["-------"] * len(all_fs)) + "|"
    lines.append(header)
    lines.append(sep)
    for sys in sorted(fs_by_system.keys()):
        row = f"| {sys} |"
        for fs in all_fs:
            cnt = fs_by_system[sys][fs]
            row += f" {cnt} |"
        lines.append(row)
    
    # Violation Form by System
    lines.append("\n### Violation Form Distribution by System\n")
    vf_by_system = defaultdict(Counter)
    for a in analyses:
        sys = a.get("system", "Unknown")
        vf = a.get("violation_form", "Unknown")
        vf_by_system[sys][vf] += 1
    
    all_vf = sorted(set(a.get("violation_form", "Unknown") for a in analyses))
    header = "| System | " + " | ".join(all_vf) + " |"
    sep = "|--------|" + "|".join(["-------"] * len(all_vf)) + "|"
    lines.append(header)
    lines.append(sep)
    for sys in sorted(vf_by_system.keys()):
        row = f"| {sys} |"
        for vf in all_vf:
            cnt = vf_by_system[sys][vf]
            row += f" {cnt} |"
        lines.append(row)
    
    # --- Vulnerability Type ---
    lines.append("\n## Impact: Vulnerability Type\n")
    vt_counts = Counter(a.get("vulnerability_type", "Unknown") for a in analyses)
    lines.append("| Vulnerability Type | Count | Percentage |")
    lines.append("|--------------------|-------|------------|")
    for vt, cnt in vt_counts.most_common():
        pct = cnt / len(analyses) * 100
        lines.append(f"| {vt} | {cnt} | {pct:.1f}% |")
    
    # --- Confidence ---
    lines.append("\n## Label Confidence\n")
    conf_counts = Counter(a.get("label_confidence", "Unknown") for a in analyses)
    lines.append("| Confidence | Count | Percentage |")
    lines.append("|------------|-------|------------|")
    for conf, cnt in conf_counts.most_common():
        pct = cnt / len(analyses) * 100
        lines.append(f"| {conf} | {cnt} | {pct:.1f}% |")
    
    return "\n".join(lines)


def main():
    print("Loading analyses...")
    analyses = load_all_analyses()
    print(f"Loaded {len(analyses)} analyses")
    
    print("Generating statistics...")
    report = generate_stats(analyses)
    
    with open(OUTPUT_FILE, "w") as f:
        f.write(report)
    
    print(f"Statistics saved to {OUTPUT_FILE}")
    print("\n" + "=" * 60)
    print(report)


if __name__ == "__main__":
    main()
