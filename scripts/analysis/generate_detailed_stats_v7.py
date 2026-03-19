#!/usr/bin/env python3
"""
Generate detailed statistics from V7 analysis results.
Produces comprehensive statistics for the empirical study.
"""

import os
import yaml
import json
from pathlib import Path
from collections import Counter, defaultdict
from typing import Dict, List, Any, Tuple
import re

RESULTS_DIR = Path("/home/ConCord/analysis_results_v7")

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


def print_separator(title: str, char: str = "="):
    print()
    print(char * 80)
    print(f" {title}")
    print(char * 80)


def print_table(headers: List[str], rows: List[List[Any]], col_widths: List[int] = None):
    """Print a formatted table."""
    if col_widths is None:
        col_widths = []
        for i, h in enumerate(headers):
            max_width = len(str(h))
            for row in rows:
                if i < len(row):
                    max_width = max(max_width, len(str(row[i])))
            col_widths.append(min(max_width + 2, 40))
    
    # Header
    header_line = "|"
    for i, h in enumerate(headers):
        header_line += f" {str(h):<{col_widths[i]}} |"
    print(header_line)
    
    # Separator
    sep_line = "|"
    for w in col_widths:
        sep_line += "-" * (w + 2) + "|"
    print(sep_line)
    
    # Rows
    for row in rows:
        row_line = "|"
        for i, cell in enumerate(row):
            if i < len(col_widths):
                row_line += f" {str(cell):<{col_widths[i]}} |"
        print(row_line)


def print_distribution(counter: Counter, total: int, title: str, top_n: int = None):
    """Print a distribution table."""
    print(f"\n### {title}\n")
    headers = ["Category", "Count", "Percentage"]
    rows = []
    items = counter.most_common(top_n) if top_n else counter.most_common()
    for cat, cnt in items:
        pct = f"{cnt / total * 100:.1f}%"
        rows.append([cat, cnt, pct])
    print_table(headers, rows)


def analyze_by_system(analyses: List[Dict], field: str) -> Dict[str, Counter]:
    """Get distribution of a field by system."""
    result = defaultdict(Counter)
    for a in analyses:
        sys = a.get("system", "Unknown")
        val = a.get(field, "Unknown")
        result[sys][val] += 1
    return result


def print_cross_table(analyses: List[Dict], row_field: str, col_field: str, title: str):
    """Print a cross-tabulation table."""
    print(f"\n### {title}\n")
    
    # Collect all values
    row_vals = sorted(set(a.get(row_field, "Unknown") for a in analyses))
    col_vals = sorted(set(a.get(col_field, "Unknown") for a in analyses))
    
    # Build counts
    counts = defaultdict(Counter)
    for a in analyses:
        rv = a.get(row_field, "Unknown")
        cv = a.get(col_field, "Unknown")
        counts[rv][cv] += 1
    
    # Print table
    headers = [row_field] + col_vals + ["Total"]
    rows = []
    for rv in row_vals:
        row = [rv]
        total = 0
        for cv in col_vals:
            cnt = counts[rv][cv]
            row.append(cnt)
            total += cnt
        row.append(total)
        rows.append(row)
    
    print_table(headers, rows)


def extract_year(date_str: str) -> str:
    """Extract year from various date formats."""
    if not date_str or date_str == "Unknown":
        return "Unknown"
    match = re.search(r"(19|20)\d{2}", str(date_str))
    return match.group(0) if match else "Unknown"


def main():
    print("Loading analyses...")
    analyses = load_all_analyses()
    total = len(analyses)
    print(f"Loaded {total} analyses\n")
    
    # =========================================================================
    # SECTION 1: OVERVIEW
    # =========================================================================
    print_separator("SECTION 1: DATASET OVERVIEW")
    
    print(f"\n### Basic Statistics\n")
    print(f"- Total bugs analyzed: {total}")
    
    # By system
    system_counts = Counter(a.get("system", "Unknown") for a in analyses)
    print_distribution(system_counts, total, "Distribution by System")
    
    # By source
    source_counts = Counter(a.get("source", "Unknown") for a in analyses)
    print_distribution(source_counts, total, "Distribution by Data Source")
    
    # By year
    year_counts = Counter(extract_year(a.get("publish_year", "Unknown")) for a in analyses)
    print_distribution(year_counts, total, "Distribution by Publish Year")
    
    # By confidence
    conf_counts = Counter(a.get("label_confidence", "Unknown") for a in analyses)
    print_distribution(conf_counts, total, "Label Confidence Distribution")
    
    # =========================================================================
    # SECTION 2: RQ1 - WHY SYNCHRONIZATION FAILS
    # =========================================================================
    print_separator("SECTION 2: RQ1 - WHY SYNCHRONIZATION FAILS")
    
    # Violation Form (Classic Taxonomy)
    vf_counts = Counter(a.get("violation_form", "Unknown") for a in analyses)
    print_distribution(vf_counts, total, "Violation Form (Classic Taxonomy)")
    
    # Sync Error
    se_counts = Counter(a.get("sync_error", "Unknown") for a in analyses)
    print_distribution(se_counts, total, "Sync Error (What Was Missing/Wrong)")
    
    # Violation Form by System
    print_cross_table(analyses, "system", "violation_form", "Violation Form by System")
    
    # Sync Error by System
    print_cross_table(analyses, "system", "sync_error", "Sync Error by System")
    
    # Violation Form vs Sync Error
    print_cross_table(analyses, "violation_form", "sync_error", "Violation Form vs Sync Error")
    
    # =========================================================================
    # SECTION 3: RQ2 - SYNCHRONIZATION PRIMITIVES
    # =========================================================================
    print_separator("SECTION 3: RQ2 - SYNCHRONIZATION PRIMITIVES")
    
    # Primitive Category
    pc_counts = Counter(a.get("primitive_category", "Unknown") for a in analyses)
    print_distribution(pc_counts, total, "Primitive Category Distribution")
    
    # Primitive Category by System
    print_cross_table(analyses, "system", "primitive_category", "Primitive Category by System")
    
    # Top Sync Primitives
    all_primitives = []
    for a in analyses:
        prims = a.get("sync_primitives_involved", [])
        if isinstance(prims, list):
            all_primitives.extend(prims)
    prim_counts = Counter(all_primitives)
    print(f"\n### Top 30 Sync Primitives Involved (Total mentions: {len(all_primitives)})\n")
    headers = ["Primitive", "Count", "Percentage"]
    rows = []
    for prim, cnt in prim_counts.most_common(30):
        pct = f"{cnt / len(all_primitives) * 100:.1f}%"
        rows.append([prim, cnt, pct])
    print_table(headers, rows)
    
    # Primitives by System
    print("\n### Top 10 Primitives by System\n")
    for sys in ["Linux", "Firefox", "MySQL"]:
        sys_analyses = [a for a in analyses if a.get("system") == sys]
        sys_prims = []
        for a in sys_analyses:
            prims = a.get("sync_primitives_involved", [])
            if isinstance(prims, list):
                sys_prims.extend(prims)
        sys_prim_counts = Counter(sys_prims)
        print(f"\n**{sys}** (Total primitives: {len(sys_prims)})")
        headers = ["Primitive", "Count"]
        rows = [[p, c] for p, c in sys_prim_counts.most_common(10)]
        print_table(headers, rows)
    
    # Primitive Category vs Sync Error
    print_cross_table(analyses, "primitive_category", "sync_error", "Primitive Category vs Sync Error")
    
    # =========================================================================
    # SECTION 4: RQ3 - HOW ARE BUGS FIXED
    # =========================================================================
    print_separator("SECTION 4: RQ3 - HOW ARE CONCURRENCY BUGS FIXED")
    
    # Fix Strategy
    fs_counts = Counter(a.get("fix_strategy", "Unknown") for a in analyses)
    print_distribution(fs_counts, total, "Fix Strategy Distribution")
    
    # Fix Strategy by System
    print_cross_table(analyses, "system", "fix_strategy", "Fix Strategy by System")
    
    # Fix Strategy vs Sync Error
    print_cross_table(analyses, "sync_error", "fix_strategy", "Sync Error vs Fix Strategy")
    
    # Fix Strategy vs Violation Form
    print_cross_table(analyses, "violation_form", "fix_strategy", "Violation Form vs Fix Strategy")
    
    # Fix Strategy vs Primitive Category
    print_cross_table(analyses, "primitive_category", "fix_strategy", "Primitive Category vs Fix Strategy")
    
    # =========================================================================
    # SECTION 5: VULNERABILITY IMPACT
    # =========================================================================
    print_separator("SECTION 5: VULNERABILITY IMPACT")
    
    # Vulnerability Type
    vt_counts = Counter(a.get("vulnerability_type", "Unknown") for a in analyses)
    print_distribution(vt_counts, total, "Vulnerability Type Distribution")
    
    # Vulnerability Type by System
    print_cross_table(analyses, "system", "vulnerability_type", "Vulnerability Type by System")
    
    # Vulnerability Type vs Sync Error
    print_cross_table(analyses, "sync_error", "vulnerability_type", "Sync Error vs Vulnerability Type")
    
    # =========================================================================
    # SECTION 6: CROSS-SYSTEM ANALYSIS
    # =========================================================================
    print_separator("SECTION 6: CROSS-SYSTEM DETAILED ANALYSIS")
    
    for sys in ["Linux", "Firefox", "MySQL"]:
        sys_analyses = [a for a in analyses if a.get("system") == sys]
        sys_total = len(sys_analyses)
        
        print(f"\n{'='*40}")
        print(f" {sys} ({sys_total} bugs, {sys_total/total*100:.1f}% of total)")
        print(f"{'='*40}")
        
        # Violation Form
        vf = Counter(a.get("violation_form", "Unknown") for a in sys_analyses)
        print_distribution(vf, sys_total, f"{sys} - Violation Form")
        
        # Sync Error
        se = Counter(a.get("sync_error", "Unknown") for a in sys_analyses)
        print_distribution(se, sys_total, f"{sys} - Sync Error")
        
        # Primitive Category
        pc = Counter(a.get("primitive_category", "Unknown") for a in sys_analyses)
        print_distribution(pc, sys_total, f"{sys} - Primitive Category")
        
        # Fix Strategy
        fs = Counter(a.get("fix_strategy", "Unknown") for a in sys_analyses)
        print_distribution(fs, sys_total, f"{sys} - Fix Strategy")
        
        # Vulnerability Type
        vt = Counter(a.get("vulnerability_type", "Unknown") for a in sys_analyses)
        print_distribution(vt, sys_total, f"{sys} - Vulnerability Type")
    
    # =========================================================================
    # SECTION 7: DETAILED BREAKDOWN TABLES
    # =========================================================================
    print_separator("SECTION 7: DETAILED BREAKDOWN TABLES")
    
    # Sync Error breakdown with percentages by system
    print("\n### Sync Error Distribution by System (with percentages)\n")
    all_se = sorted(set(a.get("sync_error", "Unknown") for a in analyses))
    headers = ["System", "Total"] + all_se
    rows = []
    for sys in ["Linux", "Firefox", "MySQL"]:
        sys_analyses = [a for a in analyses if a.get("system") == sys]
        sys_total = len(sys_analyses)
        row = [sys, sys_total]
        for se in all_se:
            cnt = sum(1 for a in sys_analyses if a.get("sync_error") == se)
            pct = cnt / sys_total * 100 if sys_total > 0 else 0
            row.append(f"{cnt} ({pct:.1f}%)")
        rows.append(row)
    print_table(headers, rows)
    
    # Fix Strategy breakdown with percentages by system
    print("\n### Fix Strategy Distribution by System (with percentages)\n")
    all_fs = sorted(set(a.get("fix_strategy", "Unknown") for a in analyses))
    headers = ["System", "Total"] + all_fs
    rows = []
    for sys in ["Linux", "Firefox", "MySQL"]:
        sys_analyses = [a for a in analyses if a.get("system") == sys]
        sys_total = len(sys_analyses)
        row = [sys, sys_total]
        for fs in all_fs:
            cnt = sum(1 for a in sys_analyses if a.get("fix_strategy") == fs)
            pct = cnt / sys_total * 100 if sys_total > 0 else 0
            row.append(f"{cnt} ({pct:.1f}%)")
        rows.append(row)
    print_table(headers, rows)
    
    # =========================================================================
    # SECTION 8: KEY FINDINGS SUMMARY
    # =========================================================================
    print_separator("SECTION 8: KEY FINDINGS SUMMARY")
    
    print("\n### Top Findings\n")
    
    # Most common violation form
    top_vf = vf_counts.most_common(1)[0]
    print(f"1. **Most common violation form**: {top_vf[0]} ({top_vf[1]} cases, {top_vf[1]/total*100:.1f}%)")
    
    # Most common sync error
    top_se = se_counts.most_common(1)[0]
    print(f"2. **Most common sync error**: {top_se[0]} ({top_se[1]} cases, {top_se[1]/total*100:.1f}%)")
    
    # Most common primitive category
    top_pc = pc_counts.most_common(1)[0]
    print(f"3. **Most common primitive category**: {top_pc[0]} ({top_pc[1]} cases, {top_pc[1]/total*100:.1f}%)")
    
    # Most common fix strategy
    top_fs = fs_counts.most_common(1)[0]
    print(f"4. **Most common fix strategy**: {top_fs[0]} ({top_fs[1]} cases, {top_fs[1]/total*100:.1f}%)")
    
    # Most common vulnerability type
    top_vt = vt_counts.most_common(1)[0]
    print(f"5. **Most common vulnerability type**: {top_vt[0]} ({top_vt[1]} cases, {top_vt[1]/total*100:.1f}%)")
    
    # Non-lock synchronization
    non_lock = sum(pc_counts[k] for k in ["Ad_Hoc", "Implicit_API", "Ordering_Primitive", "Atomic_Op"])
    print(f"6. **Non-lock synchronization**: {non_lock} cases ({non_lock/total*100:.1f}%)")
    
    # High confidence labels
    high_conf = conf_counts.get("high", 0)
    print(f"7. **High confidence labels**: {high_conf} cases ({high_conf/total*100:.1f}%)")
    
    # =========================================================================
    # SECTION 9: CORRELATION ANALYSIS
    # =========================================================================
    print_separator("SECTION 9: CORRELATION ANALYSIS")
    
    # Which sync errors lead to which vulnerability types?
    print("\n### Sync Error → Vulnerability Type Mapping\n")
    se_vt_map = defaultdict(Counter)
    for a in analyses:
        se = a.get("sync_error", "Unknown")
        vt = a.get("vulnerability_type", "Unknown")
        se_vt_map[se][vt] += 1
    
    for se in se_counts.most_common():
        se_name = se[0]
        print(f"\n**{se_name}** ({se[1]} cases):")
        for vt, cnt in se_vt_map[se_name].most_common(3):
            pct = cnt / se[1] * 100
            print(f"  - {vt}: {cnt} ({pct:.1f}%)")
    
    # Which violation forms are fixed how?
    print("\n### Violation Form → Fix Strategy Mapping\n")
    vf_fs_map = defaultdict(Counter)
    for a in analyses:
        vf = a.get("violation_form", "Unknown")
        fs = a.get("fix_strategy", "Unknown")
        vf_fs_map[vf][fs] += 1
    
    for vf in vf_counts.most_common():
        vf_name = vf[0]
        print(f"\n**{vf_name}** ({vf[1]} cases):")
        for fs, cnt in vf_fs_map[vf_name].most_common(3):
            pct = cnt / vf[1] * 100
            print(f"  - {fs}: {cnt} ({pct:.1f}%)")
    
    print("\n" + "=" * 80)
    print(" END OF DETAILED STATISTICS REPORT")
    print("=" * 80)


if __name__ == "__main__":
    main()
