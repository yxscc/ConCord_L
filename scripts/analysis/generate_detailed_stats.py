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
import itertools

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


def print_section(title: str):
    print("\n" + "=" * 80)
    print(f" {title}")
    print("=" * 80)


def print_subsection(title: str):
    print(f"\n### {title}\n")


def print_table(headers: List[str], rows: List[List], align: List[str] = None):
    """Print a formatted table."""
    if not rows:
        print("(No data)")
        return
    
    col_widths = [len(h) for h in headers]
    for row in rows:
        for i, cell in enumerate(row):
            col_widths[i] = max(col_widths[i], len(str(cell)))
    
    header_line = " | ".join(h.ljust(col_widths[i]) for i, h in enumerate(headers))
    sep_line = "-+-".join("-" * w for w in col_widths)
    
    print(header_line)
    print(sep_line)
    for row in rows:
        print(" | ".join(str(cell).ljust(col_widths[i]) for i, cell in enumerate(row)))


def get_field(analysis: Dict, field: str, default="Unknown") -> str:
    """Safely get a field value."""
    val = analysis.get(field, default)
    if val is None or val == "":
        return default
    return str(val)


def count_with_pct(counter: Counter, total: int) -> List[Tuple[str, int, str]]:
    """Convert counter to list with percentages."""
    return [(k, v, f"{v/total*100:.1f}%") for k, v in counter.most_common()]


def generate_detailed_stats(analyses: List[Dict]):
    """Generate and print detailed statistics."""
    total = len(analyses)
    
    print_section("CONCURRENCY BUG ANALYSIS - DETAILED STATISTICS (V7)")
    print(f"\nTotal Bugs Analyzed: {total}")
    print(f"Data Sources: Syzbot (Linux), Mozilla Bugzilla (Firefox), MySQL GitHub")
    
    # =========================================================================
    # SECTION 1: OVERVIEW
    # =========================================================================
    print_section("1. DATASET OVERVIEW")
    
    # 1.1 By System
    print_subsection("1.1 Distribution by System")
    system_counts = Counter(get_field(a, "system") for a in analyses)
    rows = [(sys, cnt, f"{cnt/total*100:.1f}%") for sys, cnt in system_counts.most_common()]
    print_table(["System", "Count", "Percentage"], rows)
    
    # 1.2 By Source
    print_subsection("1.2 Distribution by Data Source")
    source_counts = Counter(get_field(a, "source") for a in analyses)
    rows = [(src, cnt, f"{cnt/total*100:.1f}%") for src, cnt in source_counts.most_common()]
    print_table(["Source", "Count", "Percentage"], rows)
    
    # 1.3 By Year
    print_subsection("1.3 Distribution by Publish Year")
    year_counts = Counter(get_field(a, "publish_year") for a in analyses)
    rows = [(yr, cnt, f"{cnt/total*100:.1f}%") for yr, cnt in sorted(year_counts.items(), key=lambda x: x[0])]
    print_table(["Year", "Count", "Percentage"], rows)
    
    # 1.4 Label Confidence
    print_subsection("1.4 Label Confidence Distribution")
    conf_counts = Counter(get_field(a, "label_confidence", "med") for a in analyses)
    rows = count_with_pct(conf_counts, total)
    print_table(["Confidence", "Count", "Percentage"], rows)
    
    # =========================================================================
    # SECTION 2: RQ1 - WHY SYNCHRONIZATION FAILS
    # =========================================================================
    print_section("2. RQ1: WHY SYNCHRONIZATION FAILS")
    
    # 2.1 Violation Form (Classic Taxonomy)
    print_subsection("2.1 Violation Form (Classic Taxonomy)")
    vf_counts = Counter(get_field(a, "violation_form") for a in analyses)
    rows = count_with_pct(vf_counts, total)
    print_table(["Violation Form", "Count", "Percentage"], rows)
    
    # 2.2 Sync Error (What Was Missing/Wrong)
    print_subsection("2.2 Sync Error (What Synchronization Was Missing/Wrong)")
    se_counts = Counter(get_field(a, "sync_error") for a in analyses)
    rows = count_with_pct(se_counts, total)
    print_table(["Sync Error", "Count", "Percentage"], rows)
    
    # 2.3 Violation Form vs Sync Error Cross-tabulation
    print_subsection("2.3 Violation Form × Sync Error Cross-tabulation")
    vf_se_cross = defaultdict(Counter)
    for a in analyses:
        vf = get_field(a, "violation_form")
        se = get_field(a, "sync_error")
        vf_se_cross[vf][se] += 1
    
    all_se = sorted(set(get_field(a, "sync_error") for a in analyses))
    headers = ["Violation Form"] + all_se + ["Total"]
    rows = []
    for vf in sorted(vf_se_cross.keys()):
        row = [vf] + [vf_se_cross[vf].get(se, 0) for se in all_se] + [sum(vf_se_cross[vf].values())]
        rows.append(row)
    print_table(headers, rows)
    
    # 2.4 Sync Error by System
    print_subsection("2.4 Sync Error Distribution by System")
    se_by_system = defaultdict(Counter)
    for a in analyses:
        sys = get_field(a, "system")
        se = get_field(a, "sync_error")
        se_by_system[sys][se] += 1
    
    headers = ["System"] + sorted(all_se) + ["Total"]
    rows = []
    for sys in sorted(se_by_system.keys()):
        total_sys = sum(se_by_system[sys].values())
        row = [sys] + [se_by_system[sys].get(se, 0) for se in sorted(all_se)] + [total_sys]
        rows.append(row)
    print_table(headers, rows)
    
    # 2.5 Sync Error by System (Percentages)
    print_subsection("2.5 Sync Error Distribution by System (Row Percentages)")
    headers = ["System"] + sorted(all_se)
    rows = []
    for sys in sorted(se_by_system.keys()):
        total_sys = sum(se_by_system[sys].values())
        row = [sys] + [f"{se_by_system[sys].get(se, 0)/total_sys*100:.1f}%" for se in sorted(all_se)]
        rows.append(row)
    print_table(headers, rows)
    
    # =========================================================================
    # SECTION 3: RQ2 - SYNCHRONIZATION PRIMITIVES
    # =========================================================================
    print_section("3. RQ2: SYNCHRONIZATION PRIMITIVES")
    
    # 3.1 Primitive Category
    print_subsection("3.1 Primitive Category Distribution")
    pc_counts = Counter(get_field(a, "primitive_category") for a in analyses)
    rows = count_with_pct(pc_counts, total)
    print_table(["Primitive Category", "Count", "Percentage"], rows)
    
    # 3.2 Primitive Category by System
    print_subsection("3.2 Primitive Category by System")
    pc_by_system = defaultdict(Counter)
    for a in analyses:
        sys = get_field(a, "system")
        pc = get_field(a, "primitive_category")
        pc_by_system[sys][pc] += 1
    
    all_pc = sorted(set(get_field(a, "primitive_category") for a in analyses))
    headers = ["System"] + all_pc + ["Total"]
    rows = []
    for sys in sorted(pc_by_system.keys()):
        total_sys = sum(pc_by_system[sys].values())
        row = [sys] + [pc_by_system[sys].get(pc, 0) for pc in all_pc] + [total_sys]
        rows.append(row)
    print_table(headers, rows)
    
    # 3.3 Primitive Category by System (Percentages)
    print_subsection("3.3 Primitive Category by System (Row Percentages)")
    headers = ["System"] + all_pc
    rows = []
    for sys in sorted(pc_by_system.keys()):
        total_sys = sum(pc_by_system[sys].values())
        row = [sys] + [f"{pc_by_system[sys].get(pc, 0)/total_sys*100:.1f}%" for pc in all_pc]
        rows.append(row)
    print_table(headers, rows)
    
    # 3.4 Top Sync Primitives (All)
    print_subsection("3.4 Top 30 Sync Primitives Involved (All Systems)")
    all_primitives = []
    for a in analyses:
        prims = a.get("sync_primitives_involved", [])
        if isinstance(prims, list):
            all_primitives.extend(prims)
    prim_counts = Counter(all_primitives)
    rows = [(prim, cnt) for prim, cnt in prim_counts.most_common(30)]
    print_table(["Primitive", "Count"], rows)
    
    # 3.5 Top Primitives by System
    for sys_name in ["Linux", "Firefox", "MySQL"]:
        print_subsection(f"3.5.{['Linux', 'Firefox', 'MySQL'].index(sys_name)+1} Top 20 Primitives - {sys_name}")
        sys_prims = []
        for a in analyses:
            if get_field(a, "system") == sys_name:
                prims = a.get("sync_primitives_involved", [])
                if isinstance(prims, list):
                    sys_prims.extend(prims)
        sys_prim_counts = Counter(sys_prims)
        rows = [(prim, cnt) for prim, cnt in sys_prim_counts.most_common(20)]
        print_table(["Primitive", "Count"], rows)
    
    # 3.6 Primitive Category vs Sync Error
    print_subsection("3.6 Primitive Category × Sync Error Cross-tabulation")
    pc_se_cross = defaultdict(Counter)
    for a in analyses:
        pc = get_field(a, "primitive_category")
        se = get_field(a, "sync_error")
        pc_se_cross[pc][se] += 1
    
    headers = ["Primitive Category"] + sorted(all_se) + ["Total"]
    rows = []
    for pc in sorted(pc_se_cross.keys()):
        total_pc = sum(pc_se_cross[pc].values())
        row = [pc] + [pc_se_cross[pc].get(se, 0) for se in sorted(all_se)] + [total_pc]
        rows.append(row)
    print_table(headers, rows)
    
    # =========================================================================
    # SECTION 4: RQ3 - HOW ARE BUGS FIXED
    # =========================================================================
    print_section("4. RQ3: HOW ARE CONCURRENCY BUGS FIXED")
    
    # 4.1 Fix Strategy Distribution
    print_subsection("4.1 Fix Strategy Distribution")
    fs_counts = Counter(get_field(a, "fix_strategy") for a in analyses)
    rows = count_with_pct(fs_counts, total)
    print_table(["Fix Strategy", "Count", "Percentage"], rows)
    
    # 4.2 Fix Strategy by System
    print_subsection("4.2 Fix Strategy by System")
    fs_by_system = defaultdict(Counter)
    for a in analyses:
        sys = get_field(a, "system")
        fs = get_field(a, "fix_strategy")
        fs_by_system[sys][fs] += 1
    
    all_fs = sorted(set(get_field(a, "fix_strategy") for a in analyses))
    headers = ["System"] + all_fs + ["Total"]
    rows = []
    for sys in sorted(fs_by_system.keys()):
        total_sys = sum(fs_by_system[sys].values())
        row = [sys] + [fs_by_system[sys].get(fs, 0) for fs in all_fs] + [total_sys]
        rows.append(row)
    print_table(headers, rows)
    
    # 4.3 Fix Strategy by System (Percentages)
    print_subsection("4.3 Fix Strategy by System (Row Percentages)")
    headers = ["System"] + all_fs
    rows = []
    for sys in sorted(fs_by_system.keys()):
        total_sys = sum(fs_by_system[sys].values())
        row = [sys] + [f"{fs_by_system[sys].get(fs, 0)/total_sys*100:.1f}%" for fs in all_fs]
        rows.append(row)
    print_table(headers, rows)
    
    # 4.4 Fix Strategy vs Sync Error
    print_subsection("4.4 Fix Strategy × Sync Error Cross-tabulation")
    fs_se_cross = defaultdict(Counter)
    for a in analyses:
        fs = get_field(a, "fix_strategy")
        se = get_field(a, "sync_error")
        fs_se_cross[fs][se] += 1
    
    headers = ["Fix Strategy"] + sorted(all_se) + ["Total"]
    rows = []
    for fs in sorted(fs_se_cross.keys()):
        total_fs = sum(fs_se_cross[fs].values())
        row = [fs] + [fs_se_cross[fs].get(se, 0) for se in sorted(all_se)] + [total_fs]
        rows.append(row)
    print_table(headers, rows)
    
    # 4.5 Fix Strategy vs Violation Form
    print_subsection("4.5 Fix Strategy × Violation Form Cross-tabulation")
    fs_vf_cross = defaultdict(Counter)
    for a in analyses:
        fs = get_field(a, "fix_strategy")
        vf = get_field(a, "violation_form")
        fs_vf_cross[fs][vf] += 1
    
    all_vf = sorted(set(get_field(a, "violation_form") for a in analyses))
    headers = ["Fix Strategy"] + all_vf + ["Total"]
    rows = []
    for fs in sorted(fs_vf_cross.keys()):
        total_fs = sum(fs_vf_cross[fs].values())
        row = [fs] + [fs_vf_cross[fs].get(vf, 0) for vf in all_vf] + [total_fs]
        rows.append(row)
    print_table(headers, rows)
    
    # =========================================================================
    # SECTION 5: VULNERABILITY IMPACT
    # =========================================================================
    print_section("5. VULNERABILITY IMPACT")
    
    # 5.1 Vulnerability Type Distribution
    print_subsection("5.1 Vulnerability Type Distribution")
    vt_counts = Counter(get_field(a, "vulnerability_type") for a in analyses)
    rows = count_with_pct(vt_counts, total)
    print_table(["Vulnerability Type", "Count", "Percentage"], rows)
    
    # 5.2 Vulnerability Type by System
    print_subsection("5.2 Vulnerability Type by System")
    vt_by_system = defaultdict(Counter)
    for a in analyses:
        sys = get_field(a, "system")
        vt = get_field(a, "vulnerability_type")
        vt_by_system[sys][vt] += 1
    
    all_vt = sorted(set(get_field(a, "vulnerability_type") for a in analyses))
    headers = ["System"] + all_vt + ["Total"]
    rows = []
    for sys in sorted(vt_by_system.keys()):
        total_sys = sum(vt_by_system[sys].values())
        row = [sys] + [vt_by_system[sys].get(vt, 0) for vt in all_vt] + [total_sys]
        rows.append(row)
    print_table(headers, rows)
    
    # 5.3 Vulnerability Type vs Sync Error
    print_subsection("5.3 Vulnerability Type × Sync Error Cross-tabulation")
    vt_se_cross = defaultdict(Counter)
    for a in analyses:
        vt = get_field(a, "vulnerability_type")
        se = get_field(a, "sync_error")
        vt_se_cross[vt][se] += 1
    
    headers = ["Vulnerability Type"] + sorted(all_se) + ["Total"]
    rows = []
    for vt in sorted(vt_se_cross.keys()):
        total_vt = sum(vt_se_cross[vt].values())
        row = [vt] + [vt_se_cross[vt].get(se, 0) for se in sorted(all_se)] + [total_vt]
        rows.append(row)
    print_table(headers, rows)
    
    # =========================================================================
    # SECTION 6: CROSS-SYSTEM COMPARISON
    # =========================================================================
    print_section("6. RQ4: CROSS-SYSTEM COMPARISON")
    
    # 6.1 Summary comparison
    print_subsection("6.1 System Comparison Summary")
    
    for sys_name in ["Linux", "Firefox", "MySQL"]:
        sys_analyses = [a for a in analyses if get_field(a, "system") == sys_name]
        sys_total = len(sys_analyses)
        
        print(f"\n--- {sys_name} ({sys_total} bugs, {sys_total/total*100:.1f}% of total) ---\n")
        
        # Top Violation Forms
        vf_c = Counter(get_field(a, "violation_form") for a in sys_analyses)
        print("Top Violation Forms:")
        for vf, cnt in vf_c.most_common(3):
            print(f"  - {vf}: {cnt} ({cnt/sys_total*100:.1f}%)")
        
        # Top Sync Errors
        se_c = Counter(get_field(a, "sync_error") for a in sys_analyses)
        print("\nTop Sync Errors:")
        for se, cnt in se_c.most_common(3):
            print(f"  - {se}: {cnt} ({cnt/sys_total*100:.1f}%)")
        
        # Top Primitive Categories
        pc_c = Counter(get_field(a, "primitive_category") for a in sys_analyses)
        print("\nTop Primitive Categories:")
        for pc, cnt in pc_c.most_common(3):
            print(f"  - {pc}: {cnt} ({cnt/sys_total*100:.1f}%)")
        
        # Top Fix Strategies
        fs_c = Counter(get_field(a, "fix_strategy") for a in sys_analyses)
        print("\nTop Fix Strategies:")
        for fs, cnt in fs_c.most_common(3):
            print(f"  - {fs}: {cnt} ({cnt/sys_total*100:.1f}%)")
        
        # Top Vulnerability Types
        vt_c = Counter(get_field(a, "vulnerability_type") for a in sys_analyses)
        print("\nTop Vulnerability Types:")
        for vt, cnt in vt_c.most_common(3):
            print(f"  - {vt}: {cnt} ({cnt/sys_total*100:.1f}%)")
    
    # =========================================================================
    # SECTION 7: KEY FINDINGS SUMMARY
    # =========================================================================
    print_section("7. KEY FINDINGS SUMMARY")
    
    print("""
Based on the analysis of {total} concurrency bugs across Linux, Firefox, and MySQL:

1. VIOLATION FORMS (Classic Taxonomy):
   - DataRace is the most common ({dr_pct}), followed by Deadlock ({dl_pct})
   - OrderViolation ({ov_pct}) and AtomicityViolation ({av_pct}) are also significant

2. SYNC ERRORS (What Was Missing/Wrong):
   - Atomicity_Gap ({ag_pct}) - compound operations not atomic
   - Lock_Order_Violation ({lov_pct}) - inconsistent lock acquisition order
   - Inadequate_Lock ({il_pct}) - wrong lock variant/scope
   - Missing_Lock ({ml_pct}) - critical section not protected
   - Missing_Wait_Drain ({mwd_pct}) - async work not waited/drained
   - Missing_Barrier ({mb_pct}) - memory ordering missing

3. PRIMITIVE CATEGORIES:
   - Explicit_Lock ({el_pct}) - mutex, spinlock, rwlock
   - Ad_Hoc ({ah_pct}) - flags, state machines
   - Implicit_API ({ia_pct}) - cancel_work_sync, synchronize_rcu
   - Ordering_Primitive ({op_pct}) - barriers, WRITE_ONCE/READ_ONCE
   - Atomic_Op ({ao_pct}) - atomic_inc, cmpxchg

4. FIX STRATEGIES:
   - Refactor ({rf_pct}) dominates - restructuring code to eliminate races
   - Add_Lock ({al_pct}), Add_Barrier ({ab_pct}), Add_Wait_Drain ({awd_pct})

5. VULNERABILITY IMPACT:
   - Use-After-Free ({uaf_pct}) is the most common consequence
   - Followed by Deadlock ({dl2_pct}) and Data-Race ({dr2_pct})
""".format(
        total=total,
        dr_pct=f"{vf_counts.get('DataRace', 0)/total*100:.1f}%",
        dl_pct=f"{vf_counts.get('Deadlock', 0)/total*100:.1f}%",
        ov_pct=f"{vf_counts.get('OrderViolation', 0)/total*100:.1f}%",
        av_pct=f"{vf_counts.get('AtomicityViolation', 0)/total*100:.1f}%",
        ag_pct=f"{se_counts.get('Atomicity_Gap', 0)/total*100:.1f}%",
        lov_pct=f"{se_counts.get('Lock_Order_Violation', 0)/total*100:.1f}%",
        il_pct=f"{se_counts.get('Inadequate_Lock', 0)/total*100:.1f}%",
        ml_pct=f"{se_counts.get('Missing_Lock', 0)/total*100:.1f}%",
        mwd_pct=f"{se_counts.get('Missing_Wait_Drain', 0)/total*100:.1f}%",
        mb_pct=f"{se_counts.get('Missing_Barrier', 0)/total*100:.1f}%",
        el_pct=f"{pc_counts.get('Explicit_Lock', 0)/total*100:.1f}%",
        ah_pct=f"{pc_counts.get('Ad_Hoc', 0)/total*100:.1f}%",
        ia_pct=f"{pc_counts.get('Implicit_API', 0)/total*100:.1f}%",
        op_pct=f"{pc_counts.get('Ordering_Primitive', 0)/total*100:.1f}%",
        ao_pct=f"{pc_counts.get('Atomic_Op', 0)/total*100:.1f}%",
        rf_pct=f"{fs_counts.get('Refactor', 0)/total*100:.1f}%",
        al_pct=f"{fs_counts.get('Add_Lock', 0)/total*100:.1f}%",
        ab_pct=f"{fs_counts.get('Add_Barrier', 0)/total*100:.1f}%",
        awd_pct=f"{fs_counts.get('Add_Wait_Drain', 0)/total*100:.1f}%",
        uaf_pct=f"{vt_counts.get('Use-After-Free', 0)/total*100:.1f}%",
        dl2_pct=f"{vt_counts.get('Deadlock', 0)/total*100:.1f}%",
        dr2_pct=f"{vt_counts.get('Data-Race', 0)/total*100:.1f}%",
    ))


def main():
    print("Loading analyses...")
    analyses = load_all_analyses()
    print(f"Loaded {len(analyses)} analyses\n")
    
    generate_detailed_stats(analyses)


if __name__ == "__main__":
    main()
