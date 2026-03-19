#!/usr/bin/env python3
"""
Generate statistics from V7 analysis results for bugs from 2016-2025 only.
Filters out bugs before 2016 and produces comprehensive statistics.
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


def extract_year(date_str: str) -> str:
    """Extract year from various date formats."""
    if not date_str or date_str == "Unknown":
        return "Unknown"
    match = re.search(r"(19|20)\d{2}", str(date_str))
    return match.group(0) if match else "Unknown"


def filter_by_year_range(analyses: List[Dict], start_year: int, end_year: int) -> List[Dict]:
    """Filter analyses to exclude bugs before start_year. Keep Unknown years and years >= start_year."""
    filtered = []
    excluded_count = 0
    for a in analyses:
        year_str = extract_year(a.get("publish_year", "Unknown"))
        if year_str == "Unknown":
            filtered.append(a)  # Keep unknown years
            continue
        try:
            year = int(year_str)
            if year >= start_year:
                filtered.append(a)  # Keep years >= start_year
            else:
                excluded_count += 1  # Exclude years before start_year
        except ValueError:
            filtered.append(a)  # Keep if can't parse
    print(f"Excluded {excluded_count} bugs from before {start_year}")
    return filtered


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
    header_line = ""
    for i, h in enumerate(headers):
        header_line += f"{str(h):<{col_widths[i]}}| "
    print(header_line)
    
    # Separator
    sep_line = ""
    for w in col_widths:
        sep_line += "-" * w + "+-"
    print(sep_line)
    
    # Rows
    for row in rows:
        row_line = ""
        for i, cell in enumerate(row):
            if i < len(col_widths):
                row_line += f"{str(cell):<{col_widths[i]}}| "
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


def main():
    print("Loading analyses...")
    all_analyses = load_all_analyses()
    print(f"Loaded {len(all_analyses)} total analyses")
    
    # Filter: exclude bugs before 2016, keep Unknown years
    analyses = filter_by_year_range(all_analyses, 2016, 2025)
    total = len(analyses)
    print(f"Remaining: {total} analyses (excluding pre-2016, keeping Unknown)\n")
    
    # =========================================================================
    # HEADER
    # =========================================================================
    print_separator("CONCURRENCY BUG ANALYSIS - STATISTICS (2016-2025)")
    print(f"\nTotal Bugs Analyzed: {total}")
    print("Data Sources: Syzbot (Linux), Mozilla Bugzilla (Firefox), MySQL GitHub")
    print("Year Range: 2016-2025 + Unknown (only excluding bugs explicitly dated before 2016)")
    
    # =========================================================================
    # SECTION 1: OVERVIEW
    # =========================================================================
    print_separator("1. DATASET OVERVIEW")
    
    # By system
    system_counts = Counter(a.get("system", "Unknown") for a in analyses)
    print_distribution(system_counts, total, "1.1 Distribution by System")
    
    # By source
    source_counts = Counter(a.get("source", "Unknown") for a in analyses)
    print_distribution(source_counts, total, "1.2 Distribution by Data Source")
    
    # By year
    year_counts = Counter(extract_year(a.get("publish_year", "Unknown")) for a in analyses)
    print_distribution(year_counts, total, "1.3 Distribution by Publish Year")
    
    # By confidence
    conf_counts = Counter(a.get("label_confidence", "Unknown") for a in analyses)
    print_distribution(conf_counts, total, "1.4 Label Confidence Distribution")
    
    # =========================================================================
    # SECTION 2: RQ1 - WHY SYNCHRONIZATION FAILS
    # =========================================================================
    print_separator("2. RQ1: WHY SYNCHRONIZATION FAILS")
    
    # Violation Form (Classic Taxonomy)
    vf_counts = Counter(a.get("violation_form", "Unknown") for a in analyses)
    print_distribution(vf_counts, total, "2.1 Violation Form (Classic Taxonomy)")
    
    # Sync Error
    se_counts = Counter(a.get("sync_error", "Unknown") for a in analyses)
    print_distribution(se_counts, total, "2.2 Sync Error (What Synchronization Was Missing/Wrong)")
    
    # Violation Form vs Sync Error
    print_cross_table(analyses, "violation_form", "sync_error", "2.3 Violation Form × Sync Error Cross-tabulation")
    
    # Sync Error by System
    print("\n### 2.4 Sync Error Distribution by System\n")
    all_se = sorted(set(a.get("sync_error", "Unknown") for a in analyses))
    headers = ["System"] + all_se + ["Total"]
    rows = []
    for sys in ["Linux", "Firefox", "MySQL"]:
        sys_analyses = [a for a in analyses if a.get("system") == sys]
        sys_total = len(sys_analyses)
        row = [sys]
        for se in all_se:
            cnt = sum(1 for a in sys_analyses if a.get("sync_error") == se)
            row.append(cnt)
        row.append(sys_total)
        rows.append(row)
    print_table(headers, rows)
    
    # Sync Error by System (Row Percentages)
    print("\n### 2.5 Sync Error Distribution by System (Row Percentages)\n")
    headers = ["System"] + all_se
    rows = []
    for sys in ["Linux", "Firefox", "MySQL"]:
        sys_analyses = [a for a in analyses if a.get("system") == sys]
        sys_total = len(sys_analyses)
        row = [sys]
        for se in all_se:
            cnt = sum(1 for a in sys_analyses if a.get("sync_error") == se)
            pct = f"{cnt / sys_total * 100:.1f}%" if sys_total > 0 else "0.0%"
            row.append(pct)
        rows.append(row)
    print_table(headers, rows)
    
    # =========================================================================
    # SECTION 3: RQ2 - SYNCHRONIZATION PRIMITIVES
    # =========================================================================
    print_separator("3. RQ2: SYNCHRONIZATION PRIMITIVES")
    
    # Primitive Category
    pc_counts = Counter(a.get("primitive_category", "Unknown") for a in analyses)
    print_distribution(pc_counts, total, "3.1 Primitive Category Distribution")
    
    # Primitive Category by System
    print("\n### 3.2 Primitive Category by System\n")
    all_pc = sorted(set(a.get("primitive_category", "Unknown") for a in analyses))
    headers = ["System"] + all_pc + ["Total"]
    rows = []
    for sys in ["Linux", "Firefox", "MySQL"]:
        sys_analyses = [a for a in analyses if a.get("system") == sys]
        sys_total = len(sys_analyses)
        row = [sys]
        for pc in all_pc:
            cnt = sum(1 for a in sys_analyses if a.get("primitive_category") == pc)
            row.append(cnt)
        row.append(sys_total)
        rows.append(row)
    print_table(headers, rows)
    
    # Primitive Category by System (Row Percentages)
    print("\n### 3.3 Primitive Category by System (Row Percentages)\n")
    headers = ["System"] + all_pc
    rows = []
    for sys in ["Linux", "Firefox", "MySQL"]:
        sys_analyses = [a for a in analyses if a.get("system") == sys]
        sys_total = len(sys_analyses)
        row = [sys]
        for pc in all_pc:
            cnt = sum(1 for a in sys_analyses if a.get("primitive_category") == pc)
            pct = f"{cnt / sys_total * 100:.1f}%" if sys_total > 0 else "0.0%"
            row.append(pct)
        rows.append(row)
    print_table(headers, rows)
    
    # Top Sync Primitives
    all_primitives = []
    for a in analyses:
        prims = a.get("sync_primitives_involved", [])
        if isinstance(prims, list):
            all_primitives.extend(prims)
    prim_counts = Counter(all_primitives)
    print(f"\n### 3.4 Top 30 Sync Primitives Involved (All Systems)\n")
    headers = ["Primitive", "Count"]
    rows = [[p, c] for p, c in prim_counts.most_common(30)]
    print_table(headers, rows)
    
    # Primitives by System
    for sys in ["Linux", "Firefox", "MySQL"]:
        sys_analyses = [a for a in analyses if a.get("system") == sys]
        sys_prims = []
        for a in sys_analyses:
            prims = a.get("sync_primitives_involved", [])
            if isinstance(prims, list):
                sys_prims.extend(prims)
        sys_prim_counts = Counter(sys_prims)
        print(f"\n### 3.5.{['Linux', 'Firefox', 'MySQL'].index(sys)+1} Top 20 Primitives - {sys}\n")
        headers = ["Primitive", "Count"]
        rows = [[p, c] for p, c in sys_prim_counts.most_common(20)]
        print_table(headers, rows)
    
    # Primitive Category vs Sync Error
    print_cross_table(analyses, "primitive_category", "sync_error", "3.6 Primitive Category × Sync Error Cross-tabulation")
    
    # =========================================================================
    # SECTION 4: RQ3 - HOW ARE BUGS FIXED
    # =========================================================================
    print_separator("4. RQ3: HOW ARE CONCURRENCY BUGS FIXED")
    
    # Fix Strategy
    fs_counts = Counter(a.get("fix_strategy", "Unknown") for a in analyses)
    print_distribution(fs_counts, total, "4.1 Fix Strategy Distribution")
    
    # Fix Strategy by System
    print("\n### 4.2 Fix Strategy by System\n")
    all_fs = sorted(set(a.get("fix_strategy", "Unknown") for a in analyses))
    headers = ["System"] + all_fs + ["Total"]
    rows = []
    for sys in ["Linux", "Firefox", "MySQL"]:
        sys_analyses = [a for a in analyses if a.get("system") == sys]
        sys_total = len(sys_analyses)
        row = [sys]
        for fs in all_fs:
            cnt = sum(1 for a in sys_analyses if a.get("fix_strategy") == fs)
            row.append(cnt)
        row.append(sys_total)
        rows.append(row)
    print_table(headers, rows)
    
    # Fix Strategy by System (Row Percentages)
    print("\n### 4.3 Fix Strategy by System (Row Percentages)\n")
    headers = ["System"] + all_fs
    rows = []
    for sys in ["Linux", "Firefox", "MySQL"]:
        sys_analyses = [a for a in analyses if a.get("system") == sys]
        sys_total = len(sys_analyses)
        row = [sys]
        for fs in all_fs:
            cnt = sum(1 for a in sys_analyses if a.get("fix_strategy") == fs)
            pct = f"{cnt / sys_total * 100:.1f}%" if sys_total > 0 else "0.0%"
            row.append(pct)
        rows.append(row)
    print_table(headers, rows)
    
    # Fix Strategy vs Sync Error
    print_cross_table(analyses, "fix_strategy", "sync_error", "4.4 Fix Strategy × Sync Error Cross-tabulation")
    
    # Fix Strategy vs Violation Form
    print_cross_table(analyses, "fix_strategy", "violation_form", "4.5 Fix Strategy × Violation Form Cross-tabulation")
    
    # =========================================================================
    # SECTION 5: VULNERABILITY IMPACT
    # =========================================================================
    print_separator("5. VULNERABILITY IMPACT")
    
    # Vulnerability Type
    vt_counts = Counter(a.get("vulnerability_type", "Unknown") for a in analyses)
    print_distribution(vt_counts, total, "5.1 Vulnerability Type Distribution")
    
    # Vulnerability Type by System
    print("\n### 5.2 Vulnerability Type by System\n")
    all_vt = sorted(set(a.get("vulnerability_type", "Unknown") for a in analyses))
    headers = ["System"] + all_vt + ["Total"]
    rows = []
    for sys in ["Linux", "Firefox", "MySQL"]:
        sys_analyses = [a for a in analyses if a.get("system") == sys]
        sys_total = len(sys_analyses)
        row = [sys]
        for vt in all_vt:
            cnt = sum(1 for a in sys_analyses if a.get("vulnerability_type") == vt)
            row.append(cnt)
        row.append(sys_total)
        rows.append(row)
    print_table(headers, rows)
    
    # Vulnerability Type vs Sync Error
    print_cross_table(analyses, "vulnerability_type", "sync_error", "5.3 Vulnerability Type × Sync Error Cross-tabulation")
    
    # =========================================================================
    # SECTION 6: CROSS-SYSTEM COMPARISON
    # =========================================================================
    print_separator("6. RQ4: CROSS-SYSTEM COMPARISON")
    
    print("\n### 6.1 System Comparison Summary\n")
    
    for sys in ["Linux", "Firefox", "MySQL"]:
        sys_analyses = [a for a in analyses if a.get("system") == sys]
        sys_total = len(sys_analyses)
        
        print(f"\n--- {sys} ({sys_total} bugs, {sys_total/total*100:.1f}% of total) ---\n")
        
        # Top Violation Forms
        vf = Counter(a.get("violation_form", "Unknown") for a in sys_analyses)
        print("Top Violation Forms:")
        for form, cnt in vf.most_common(3):
            print(f"  - {form}: {cnt} ({cnt/sys_total*100:.1f}%)")
        
        # Top Sync Errors
        se = Counter(a.get("sync_error", "Unknown") for a in sys_analyses)
        print("\nTop Sync Errors:")
        for err, cnt in se.most_common(3):
            print(f"  - {err}: {cnt} ({cnt/sys_total*100:.1f}%)")
        
        # Top Primitive Categories
        pc = Counter(a.get("primitive_category", "Unknown") for a in sys_analyses)
        print("\nTop Primitive Categories:")
        for cat, cnt in pc.most_common(3):
            print(f"  - {cat}: {cnt} ({cnt/sys_total*100:.1f}%)")
        
        # Top Fix Strategies
        fs = Counter(a.get("fix_strategy", "Unknown") for a in sys_analyses)
        print("\nTop Fix Strategies:")
        for strat, cnt in fs.most_common(3):
            print(f"  - {strat}: {cnt} ({cnt/sys_total*100:.1f}%)")
        
        # Top Vulnerability Types
        vt = Counter(a.get("vulnerability_type", "Unknown") for a in sys_analyses)
        print("\nTop Vulnerability Types:")
        for vuln, cnt in vt.most_common(3):
            print(f"  - {vuln}: {cnt} ({cnt/sys_total*100:.1f}%)")
    
    # =========================================================================
    # SECTION 7: KEY FINDINGS SUMMARY
    # =========================================================================
    print_separator("7. KEY FINDINGS SUMMARY")
    
    print(f"\nBased on the analysis of {total} concurrency bugs across Linux, Firefox, and MySQL (2016-2025):\n")
    
    print("1. VIOLATION FORMS (Classic Taxonomy):")
    for form, cnt in vf_counts.most_common(4):
        print(f"   - {form}: {cnt} ({cnt/total*100:.1f}%)")
    
    print("\n2. SYNC ERRORS (What Was Missing/Wrong):")
    for err, cnt in se_counts.most_common():
        if err != "Unknown":
            print(f"   - {err}: {cnt} ({cnt/total*100:.1f}%)")
    
    print("\n3. PRIMITIVE CATEGORIES:")
    for cat, cnt in pc_counts.most_common():
        if cat != "Unknown":
            print(f"   - {cat}: {cnt} ({cnt/total*100:.1f}%)")
    
    print("\n4. FIX STRATEGIES:")
    for strat, cnt in fs_counts.most_common():
        if strat != "Unknown":
            print(f"   - {strat}: {cnt} ({cnt/total*100:.1f}%)")
    
    print("\n5. VULNERABILITY IMPACT:")
    for vuln, cnt in vt_counts.most_common():
        if vuln != "Unknown":
            print(f"   - {vuln}: {cnt} ({cnt/total*100:.1f}%)")
    
    print("\n" + "=" * 80)
    print(" END OF STATISTICS REPORT (2016-2025)")
    print("=" * 80)


if __name__ == "__main__":
    main()
