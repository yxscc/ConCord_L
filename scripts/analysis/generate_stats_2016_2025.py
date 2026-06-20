#!/usr/bin/env python3
"""
Generate strict 2016-2025 statistics with recovered years and temporal cross-tabs.

Usage:
    python scripts/analysis/generate_stats_2016_2025.py [--output analysis_stats_2016_2025.txt]
"""

from __future__ import annotations

import argparse
import io
import sys
from collections import Counter
from contextlib import redirect_stdout
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple

import yaml

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "analysis"))

from year_recovery import recover_years  # noqa: E402

RESULTS_DIR = ROOT / "analysis_results_v7"
DEFAULT_OUTPUT = ROOT / "analysis_stats_2016_2025.txt"

YEAR_START = 2016
YEAR_END = 2025

SYNC_ERRORS_FOCUS = [
    "Atomicity_Gap",
    "Missing_Wait_Drain",
    "Missing_Barrier",
    "Missing_Lock",
    "Lock_Order_Violation",
    "Inadequate_Lock",
    "Missing_Signal_Notify",
]

PRIMITIVE_FOCUS = [
    "Explicit_Lock",
    "Implicit_API",
    "Ad_Hoc",
    "Ordering_Primitive",
    "Atomic_Op",
]

VULN_FOCUS = [
    "Use-After-Free",
    "Deadlock",
    "Data-Race",
    "Incorrect-Synchronization",
    "Null-Pointer-Dereference",
    "Double-Free",
    "Resource-Leak",
    "Other",
]

FIX_FOCUS = [
    "Refactor",
    "Add_Lock",
    "Add_Wait_Drain",
    "Add_Barrier",
    "Change_Lock",
    "Add_Atomic",
    "Reorder_Lock",
    "Add_Signal",
]

SYSTEMS = ["Linux", "Firefox", "MySQL"]
EARLY_YEAR_CUTOFF = 2018
LATE_YEAR_CUTOFF = 2023
MIN_LATE_SAMPLE = 20


def load_all_analyses() -> List[Dict]:
    results = []
    for path in sorted(RESULTS_DIR.glob("*.yml")):
        if path.name == "analysis_summary.json":
            continue
        with open(path, encoding="utf-8") as f:
            data = yaml.safe_load(f)
        if data:
            results.append(data)
    return results


def enrich_with_years(analyses: List[Dict]) -> List[Dict]:
    enriched = []
    for analysis in analyses:
        item = dict(analysis)
        resolved = recover_years(analysis)
        item["_publish_year"] = resolved["publish_year"]
        item["_fix_year"] = resolved["fix_year"]
        item["_publish_source"] = resolved["publish_source"]
        enriched.append(item)
    return enriched


def filter_strict_range(analyses: List[Dict], start: int, end: int) -> Tuple[List[Dict], Dict]:
    kept = []
    stats = Counter()
    for analysis in analyses:
        year = analysis.get("_publish_year")
        if year is None:
            stats["excluded_unresolved_year"] += 1
            continue
        if year < start:
            stats["excluded_before_start"] += 1
            continue
        if year > end:
            stats["excluded_after_end"] += 1
            continue
        kept.append(analysis)
        stats["kept"] += 1
    return kept, dict(stats)


def print_separator(title: str, char: str = "=", width: int = 88) -> None:
    print()
    print(char * width)
    print(f" {title}")
    print(char * width)


def print_table(headers: Sequence[str], rows: Sequence[Sequence], col_widths: Optional[List[int]] = None) -> None:
    if col_widths is None:
        col_widths = []
        for idx, header in enumerate(headers):
            width = len(str(header))
            for row in rows:
                if idx < len(row):
                    width = max(width, len(str(row[idx])))
            col_widths.append(min(width + 2, 28))

    header_line = "".join(f"{str(h):<{col_widths[i]}}| " for i, h in enumerate(headers))
    print(header_line)
    print("".join("-" * w + "+-" for w in col_widths))
    for row in rows:
        line = ""
        for idx, cell in enumerate(row):
            if idx < len(col_widths):
                line += f"{str(cell):<{col_widths[idx]}}| "
        print(line)


def print_distribution(counter: Counter, total: int, title: str, top_n: Optional[int] = None) -> None:
    print(f"\n### {title}\n")
    rows = []
    items = counter.most_common(top_n) if top_n else counter.most_common()
    for category, count in items:
        rows.append([category, count, f"{count / total * 100:.1f}%"])
    print_table(["Category", "Count", "Percentage"], rows)


def year_range(start: int, end: int) -> List[int]:
    return list(range(start, end + 1))


def crosstab_counts(
    analyses: List[Dict],
    row_values: Sequence,
    col_values: Sequence,
    row_key,
    col_key,
) -> Dict[Tuple, int]:
    counts: Dict[Tuple, int] = Counter()
    for item in analyses:
        counts[(row_key(item), col_key(item))] += 1
    return counts


def print_crosstab(
    analyses: List[Dict],
    title: str,
    row_values: Sequence,
    col_values: Sequence,
    row_key,
    col_key,
    row_label: str,
    col_label: str,
    counts_only: bool = False,
    row_pct_only: bool = False,
) -> None:
    counts = crosstab_counts(analyses, row_values, col_values, row_key, col_key)
    headers = [row_label] + [str(c) for c in col_values] + ["Total"]

    if not row_pct_only:
        print(f"\n### {title}\n")
        table_rows = []
        for row in row_values:
            line = [row]
            total = 0
            for col in col_values:
                count = counts.get((row, col), 0)
                line.append(count)
                total += count
            line.append(total)
            table_rows.append(line)
        print_table(headers, table_rows)

    if row_pct_only or not counts_only:
        if row_pct_only:
            print(f"\n### {title}\n")
        else:
            print()
            print(f"### {title} (Row %)\n")
        pct_rows = []
        for row in row_values:
            total = sum(counts.get((row, col), 0) for col in col_values)
            line = [row]
            for col in col_values:
                count = counts.get((row, col), 0)
                pct = f"{count / total * 100:.1f}%" if total else "0.0%"
                line.append(pct)
            line.append(total)
            pct_rows.append(line)
        print_table(headers, pct_rows)


def share(counter: Counter, key: str, total: int) -> float:
    return counter.get(key, 0) / total * 100 if total else 0.0


def filter_system(analyses: List[Dict], system: str) -> List[Dict]:
    return [item for item in analyses if item.get("system") == system]


def years_for_system(analyses: List[Dict], system: str) -> List[int]:
    counts = Counter(item.get("_publish_year") for item in filter_system(analyses, system))
    return [year for year in year_range(YEAR_START, YEAR_END) if counts.get(year, 0) > 0]


def period_items(analyses: List[Dict], start_year: int, end_year: int) -> List[Dict]:
    return [item for item in analyses if start_year <= item.get("_publish_year", 0) <= end_year]


def print_system_temporal_block(
    analyses: List[Dict],
    system: str,
    section_id: str,
) -> None:
    subset = filter_system(analyses, system)
    n = len(subset)
    years = years_for_system(analyses, system)
    if not subset:
        print(f"\n### {section_id} {system}: no data\n")
        return

    year_counts = Counter(item.get("_publish_year") for item in subset)
    min_year = min(years)
    max_year = max(years)
    print(f"\n### {section_id} {system} (N={n}, years {min_year}-{max_year})\n")
    rows = [[str(y), year_counts[y], f"{year_counts[y] / n * 100:.1f}%"] for y in years]
    print_table(["Year", "Count", "Pct within system"], rows)

    row_key_year = lambda item: item.get("_publish_year")

    print_crosstab(
        subset,
        f"{section_id}.1 {system}: Year x Sync Error (counts)",
        years,
        SYNC_ERRORS_FOCUS + ["Unknown"],
        row_key_year,
        lambda item: item.get("sync_error", "Unknown"),
        "year",
        "sync_error",
        counts_only=True,
    )
    print_crosstab(
        subset,
        f"{section_id}.2 {system}: Year x Sync Error (row % within year)",
        years,
        SYNC_ERRORS_FOCUS,
        row_key_year,
        lambda item: item.get("sync_error", "Unknown"),
        "year",
        "sync_error",
        row_pct_only=True,
    )
    print_crosstab(
        subset,
        f"{section_id}.3 {system}: Year x Primitive Category (row % within year)",
        years,
        PRIMITIVE_FOCUS,
        row_key_year,
        lambda item: item.get("primitive_category", "Unknown"),
        "year",
        "primitive_category",
        row_pct_only=True,
    )
    print_crosstab(
        subset,
        f"{section_id}.4 {system}: Year x Vulnerability Type (row % within year)",
        years,
        ["Use-After-Free", "Deadlock", "Data-Race", "Incorrect-Synchronization"],
        row_key_year,
        lambda item: item.get("vulnerability_type", "Unknown"),
        "year",
        "vulnerability_type",
        row_pct_only=True,
    )
    print_crosstab(
        subset,
        f"{section_id}.5 {system}: Year x Fix Strategy (row % within year)",
        years,
        ["Refactor", "Add_Lock", "Add_Wait_Drain", "Add_Barrier", "Change_Lock", "Add_Atomic"],
        row_key_year,
        lambda item: item.get("fix_strategy", "Unknown"),
        "year",
        "fix_strategy",
        row_pct_only=True,
    )

    uaf_items = [item for item in subset if item.get("vulnerability_type") == "Use-After-Free"]
    if uaf_items:
        print_crosstab(
            uaf_items,
            f"{section_id}.6 {system}: UAF Year x Sync Error (row % within year)",
            years,
            ["Missing_Wait_Drain", "Atomicity_Gap", "Missing_Lock", "Inadequate_Lock", "Missing_Barrier"],
            row_key_year,
            lambda item: item.get("sync_error", "Unknown"),
            "year",
            "sync_error",
            row_pct_only=True,
        )


def write_per_system_temporal_conclusions(analyses: List[Dict]) -> None:
    print_separator("10. PER-SYSTEM TEMPORAL CONCLUSIONS")
    print(
        "\nOverall temporal trends mix three very different year compositions "
        "(Firefox clustered in 2016-2018 by Bugzilla creation year; Linux by syzbot fix year; "
        "MySQL by GitHub commit year). Below: early (2016-2018) vs late (2023-2025) within each system."
    )

    for system in SYSTEMS:
        subset = filter_system(analyses, system)
        n = len(subset)
        early = period_items(subset, YEAR_START, EARLY_YEAR_CUTOFF)
        late = period_items(subset, LATE_YEAR_CUTOFF, YEAR_END)
        early_n = len(early)
        late_n = len(late)

        print(f"\n--- {system} (N={n}, early={early_n}, late={late_n}) ---")

        if late_n < MIN_LATE_SAMPLE:
            print(
                f"Sparse late-period coverage (only {late_n} bugs in 2023-2025); "
                "avoid strong temporal claims for this system. Use for cross-sectional comparison only."
            )
            if early_n:
                se = Counter(item.get("sync_error", "Unknown") for item in early)
                pc = Counter(item.get("primitive_category", "Unknown") for item in early)
                print(
                    f"2016-2018 snapshot: top sync_error={se.most_common(1)[0][0]} "
                    f"({share(se, se.most_common(1)[0][0], early_n):.1f}%), "
                    f"top primitive={pc.most_common(1)[0][0]} "
                    f"({share(pc, pc.most_common(1)[0][0], early_n):.1f}%)."
                )
            continue

        se_early = Counter(item.get("sync_error", "Unknown") for item in early)
        se_late = Counter(item.get("sync_error", "Unknown") for item in late)
        pc_early = Counter(item.get("primitive_category", "Unknown") for item in early)
        pc_late = Counter(item.get("primitive_category", "Unknown") for item in late)
        fs_early = Counter(item.get("fix_strategy", "Unknown") for item in early)
        fs_late = Counter(item.get("fix_strategy", "Unknown") for item in late)

        top_rise = max(SYNC_ERRORS_FOCUS, key=lambda k: share(se_late, k, late_n) - share(se_early, k, early_n))
        top_fall = min(SYNC_ERRORS_FOCUS, key=lambda k: share(se_late, k, late_n) - share(se_early, k, early_n))
        print(
            f"Sync error: {top_rise} up "
            f"({share(se_early, top_rise, early_n):.1f}% -> {share(se_late, top_rise, late_n):.1f}%), "
            f"{top_fall} down "
            f"({share(se_early, top_fall, early_n):.1f}% -> {share(se_late, top_fall, late_n):.1f}%). "
            f"Implicit_API+Ad_Hoc primitives: "
            f"{share(pc_early, 'Implicit_API', early_n) + share(pc_early, 'Ad_Hoc', early_n):.1f}% -> "
            f"{share(pc_late, 'Implicit_API', late_n) + share(pc_late, 'Ad_Hoc', late_n):.1f}%. "
            f"Refactor fixes: {share(fs_early, 'Refactor', early_n):.1f}% -> "
            f"{share(fs_late, 'Refactor', late_n):.1f}%."
        )


def write_temporal_conclusions(analyses: List[Dict], total: int) -> None:
    years = year_range(YEAR_START, YEAR_END)
    early = [item for item in analyses if item.get("_publish_year", 0) <= 2018]
    late = [item for item in analyses if item.get("_publish_year", 0) >= 2023]
    early_n = len(early)
    late_n = len(late)

    print_separator("9. OVERALL TEMPORAL ANALYSIS CONCLUSIONS")

    print(
        f"\nStrict sample: {total} concurrency bugs with resolved years in "
        f"{YEAR_START}-{YEAR_END} (no Unknown bucket; pre-2016 and post-2025 excluded after recovery)."
    )
    print(
        "Year semantics: Firefox uses Bugzilla creation year; Linux (syzbot) and MySQL use "
        "primary fix-commit year as the publish proxy."
    )

    counts = crosstab_counts(
        analyses,
        years,
        ["Linux", "Firefox", "MySQL"],
        row_key=lambda item: item.get("_publish_year"),
        col_key=lambda item: item.get("system", "Unknown"),
    )
    linux_share_early = sum(counts.get((y, "Linux"), 0) for y in [2016, 2017, 2018])
    linux_share_late = sum(counts.get((y, "Linux"), 0) for y in [2023, 2024, 2025])
    print(
        f"\n1. Dataset composition over time: Linux remains dominant throughout "
        f"({linux_share_early / max(early_n, 1) * 100:.1f}% in 2016-2018 vs "
        f"{linux_share_late / max(late_n, 1) * 100:.1f}% in 2023-2025). "
        "MySQL and Firefox are thinner strata but still present in later years, so cross-system "
        "claims should be framed as Linux-led with Firefox/MySQL spot checks, not equal-N comparisons."
    )

    se_early = Counter(item.get("sync_error", "Unknown") for item in early)
    se_late = Counter(item.get("sync_error", "Unknown") for item in late)
    early_shares = {k: share(se_early, k, early_n) for k in SYNC_ERRORS_FOCUS}
    late_shares = {k: share(se_late, k, late_n) for k in SYNC_ERRORS_FOCUS}
    rising = sorted(SYNC_ERRORS_FOCUS, key=lambda k: late_shares[k] - early_shares[k], reverse=True)
    falling = sorted(SYNC_ERRORS_FOCUS, key=lambda k: late_shares[k] - early_shares[k])
    mwd_early = share(se_early, "Missing_Wait_Drain", early_n)
    mwd_late = share(se_late, "Missing_Wait_Drain", late_n)
    mwd_trend = "rises" if mwd_late > mwd_early else "falls"
    print(
        f"\n2. Protocol failures are not static: comparing 2016-2018 ({early_n}) vs 2023-2025 ({late_n}), "
        f"Missing_Wait_Drain {mwd_trend} from {mwd_early:.1f}% to {mwd_late:.1f}%, while Inadequate_Lock "
        f"moves from {share(se_early, 'Inadequate_Lock', early_n):.1f}% to "
        f"{share(se_late, 'Inadequate_Lock', late_n):.1f}% and Lock_Order_Violation from "
        f"{share(se_early, 'Lock_Order_Violation', early_n):.1f}% to "
        f"{share(se_late, 'Lock_Order_Violation', late_n):.1f}%. "
        f"Atomicity_Gap remains prominent ({share(se_early, 'Atomicity_Gap', early_n):.1f}% -> "
        f"{share(se_late, 'Atomicity_Gap', late_n):.1f}%). "
        f"Largest 2016-18 -> 2023-25 share increases: {', '.join(rising[:3])}; "
        f"largest decreases: {', '.join(falling[:3])}."
    )

    pc_early = Counter(item.get("primitive_category", "Unknown") for item in early)
    pc_late = Counter(item.get("primitive_category", "Unknown") for item in late)
    implicit_ad_hoc_early = share(pc_early, "Implicit_API", early_n) + share(pc_early, "Ad_Hoc", early_n)
    implicit_ad_hoc_late = share(pc_late, "Implicit_API", late_n) + share(pc_late, "Ad_Hoc", late_n)
    print(
        f"\n3. Lock-centric primitives do not explain most fixes: Explicit_Lock is only "
        f"{share(pc_early, 'Explicit_Lock', early_n):.1f}%->{share(pc_late, 'Explicit_Lock', late_n):.1f}% "
        f"(2016-18 -> 2023-25), while Implicit_API + Ad_Hoc combined stay high at "
        f"{implicit_ad_hoc_early:.1f}%->{implicit_ad_hoc_late:.1f}%. "
        "This supports the claim that tools focused on mutex/spinlock pairing miss lifecycle, ordering, "
        "and protocol-level synchronization work."
    )

    uaf_items = [item for item in analyses if item.get("vulnerability_type") == "Use-After-Free"]
    uaf_n = len(uaf_items)
    uaf_causes = Counter(item.get("sync_error", "Unknown") for item in uaf_items)
    top_uaf_cause = uaf_causes.most_common(2)
    uaf_early = [item for item in uaf_items if item.get("_publish_year", 0) <= 2018]
    uaf_late = [item for item in uaf_items if item.get("_publish_year", 0) >= 2023]
    uaf_early_causes = Counter(item.get("sync_error", "Unknown") for item in uaf_early)
    uaf_late_causes = Counter(item.get("sync_error", "Unknown") for item in uaf_late)
    cause_a = top_uaf_cause[0][0] if top_uaf_cause else "Unknown"
    cause_b = top_uaf_cause[1][0] if len(top_uaf_cause) > 1 else "Unknown"
    print(
        f"\n4. UAF is temporally stable and mechanistically driven: UAF is "
        f"{uaf_n / total * 100:.1f}% of the corpus ({uaf_n} cases). "
        f"Overall, {cause_a} ({share(uaf_causes, cause_a, uaf_n):.1f}%) and {cause_b} "
        f"({share(uaf_causes, cause_b, uaf_n):.1f}%) dominate. "
        f"In 2016-2018, Missing_Wait_Drain accounts for {share(uaf_early_causes, 'Missing_Wait_Drain', max(len(uaf_early), 1)):.1f}% "
        f"of UAF; in 2023-2025 it is {share(uaf_late_causes, 'Missing_Wait_Drain', max(len(uaf_late), 1)):.1f}%, "
        f"with Atomicity_Gap at {share(uaf_late_causes, 'Atomicity_Gap', max(len(uaf_late), 1)):.1f}% - "
        "consistent with async/lifecycle races becoming more salient in recent kernels."
    )

    fs_early = Counter(item.get("fix_strategy", "Unknown") for item in early)
    fs_late = Counter(item.get("fix_strategy", "Unknown") for item in late)
    refactor_early = share(fs_early, "Refactor", early_n)
    refactor_late = share(fs_late, "Refactor", late_n)
    refactor_trend = "rises" if refactor_late > refactor_early else "remains high but dips"
    print(
        f"\n5. Fixes are structural, not lock-only: Refactor {refactor_trend} "
        f"({refactor_early:.1f}% in 2016-2018 -> {refactor_late:.1f}% in 2023-2025), "
        f"while Add_Lock stays low ({share(fs_early, 'Add_Lock', early_n):.1f}% -> "
        f"{share(fs_late, 'Add_Lock', late_n):.1f}%). "
        f"Add_Wait_Drain and Add_Barrier together account for "
        f"{share(fs_early, 'Add_Wait_Drain', early_n) + share(fs_early, 'Add_Barrier', early_n):.1f}% -> "
        f"{share(fs_late, 'Add_Wait_Drain', late_n) + share(fs_late, 'Add_Barrier', late_n):.1f}% of fixes. "
        "This rebuts the 'just add a lock' narrative: developers repeatedly reshape protocols, "
        "drain async work, or add ordering - not only acquire mutexes."
    )


def generate_report(all_analyses: List[Dict], enriched: List[Dict], analyses: List[Dict], filter_stats: Dict) -> None:
    total = len(analyses)
    recovery_stats = Counter(item.get("_publish_source") for item in enriched if item.get("_publish_source"))
    excluded_pre2016 = filter_stats.get("excluded_before_start", 0)
    excluded_post2025 = filter_stats.get("excluded_after_end", 0)
    excluded_unresolved = filter_stats.get("excluded_unresolved_year", 0)

    print_separator("CONCURRENCY BUG ANALYSIS - STATISTICS (STRICT 2016-2025)")
    print(f"\nTotal Bugs Analyzed: {total}")
    print("Data Sources: Syzbot (Linux), Mozilla Bugzilla (Firefox), MySQL GitHub")
    print(f"Year Range: STRICT {YEAR_START}-{YEAR_END} after metadata/patch year recovery")
    print(f"Loaded analyses: {len(all_analyses)}")
    print(
        f"Excluded: {excluded_pre2016} before {YEAR_START}, "
        f"{excluded_post2025} after {YEAR_END}, "
        f"{excluded_unresolved} unresolved year"
    )
    print(
        "Publish-year semantics: Firefox=Bugzilla creation; "
        "Linux/MySQL=primary fix-commit year (proxy for disclosure/fix timeline)"
    )

    print_separator("1. DATASET OVERVIEW (STRICT YEAR FILTER)")
    print_distribution(Counter(item.get("system", "Unknown") for item in analyses), total, "1.1 Distribution by System")
    print_distribution(Counter(item.get("source", "Unknown") for item in analyses), total, "1.2 Distribution by Data Source")
    print_distribution(
        Counter({str(y): c for y, c in sorted(Counter(item.get("_publish_year") for item in analyses).items())}),
        total,
        "1.3 Distribution by Publish Year (Recovered, Strict 2016-2025)",
    )

    years = year_range(YEAR_START, YEAR_END)
    row_key_year = lambda item: item.get("_publish_year")

    print_crosstab(
        analyses,
        "1.4 Year x System (counts)",
        years,
        ["Linux", "Firefox", "MySQL"],
        row_key_year,
        lambda item: item.get("system", "Unknown"),
        "year",
        "system",
        counts_only=True,
    )
    print_crosstab(
        analyses,
        "1.5 Year x Source (counts)",
        years,
        ["syzbot", "mysql_github", "mozilla_bugzilla"],
        row_key_year,
        lambda item: item.get("source", "Unknown"),
        "year",
        "source",
        counts_only=True,
    )

    print_separator("2. RQ1 TEMPORAL: SYNC ERROR OVER TIME")
    print_crosstab(
        analyses,
        "2.1 Year x Sync Error (counts)",
        years,
        SYNC_ERRORS_FOCUS + ["Unknown"],
        row_key_year,
        lambda item: item.get("sync_error", "Unknown"),
        "year",
        "sync_error",
    )
    print_crosstab(
        analyses,
        "2.2 Year x Sync Error (row % within year)",
        years,
        SYNC_ERRORS_FOCUS,
        row_key_year,
        lambda item: item.get("sync_error", "Unknown"),
        "year",
        "sync_error",
        row_pct_only=True,
    )

    print_separator("3. RQ2 TEMPORAL: PRIMITIVE CATEGORY OVER TIME")
    print_crosstab(
        analyses,
        "3.1 Year x Primitive Category (counts)",
        years,
        PRIMITIVE_FOCUS + ["Unknown"],
        row_key_year,
        lambda item: item.get("primitive_category", "Unknown"),
        "year",
        "primitive_category",
    )
    print_crosstab(
        analyses,
        "3.2 Year x Primitive Category (row % within year)",
        years,
        PRIMITIVE_FOCUS,
        row_key_year,
        lambda item: item.get("primitive_category", "Unknown"),
        "year",
        "primitive_category",
        row_pct_only=True,
    )

    print_separator("4. TEMPORAL: VULNERABILITY / CONSEQUENCE OVER TIME")
    print_crosstab(
        analyses,
        "4.1 Year x Vulnerability Type (counts)",
        years,
        VULN_FOCUS + ["Unknown"],
        row_key_year,
        lambda item: item.get("vulnerability_type", "Unknown"),
        "year",
        "vulnerability_type",
    )
    print_crosstab(
        analyses,
        "4.2 Year x Vulnerability Type (row % within year)",
        years,
        ["Use-After-Free", "Deadlock", "Data-Race", "Incorrect-Synchronization"],
        row_key_year,
        lambda item: item.get("vulnerability_type", "Unknown"),
        "year",
        "vulnerability_type",
        row_pct_only=True,
    )

    uaf_items = [item for item in analyses if item.get("vulnerability_type") == "Use-After-Free"]
    print_crosstab(
        uaf_items,
        "4.3 UAF only: Year x Sync Error (causal cross-tab, counts)",
        years,
        ["Missing_Wait_Drain", "Atomicity_Gap", "Missing_Lock", "Inadequate_Lock", "Missing_Barrier", "Unknown"],
        row_key_year,
        lambda item: item.get("sync_error", "Unknown"),
        "year",
        "sync_error",
    )
    print_crosstab(
        uaf_items,
        "4.4 UAF only: Year x Sync Error (row % within year)",
        years,
        ["Missing_Wait_Drain", "Atomicity_Gap", "Missing_Lock", "Inadequate_Lock", "Missing_Barrier"],
        row_key_year,
        lambda item: item.get("sync_error", "Unknown"),
        "year",
        "sync_error",
        row_pct_only=True,
    )

    print_separator("5. RQ3 TEMPORAL: FIX STRATEGY OVER TIME")
    print_crosstab(
        analyses,
        "5.1 Year x Fix Strategy (counts)",
        years,
        FIX_FOCUS + ["Unknown"],
        row_key_year,
        lambda item: item.get("fix_strategy", "Unknown"),
        "year",
        "fix_strategy",
    )
    print_crosstab(
        analyses,
        "5.2 Year x Fix Strategy (row % within year)",
        years,
        ["Refactor", "Add_Lock", "Add_Wait_Drain", "Add_Barrier", "Change_Lock", "Add_Atomic"],
        row_key_year,
        lambda item: item.get("fix_strategy", "Unknown"),
        "year",
        "fix_strategy",
        row_pct_only=True,
    )

    print_separator("6. TEMPORAL ANALYSIS BY SYSTEM")
    print(
        "\nPer-system tables control for composition bias in Section 2-5. "
        "Note: Firefox years reflect Bugzilla filing date; Linux/MySQL reflect fix-commit year."
    )
    for idx, system in enumerate(SYSTEMS, start=1):
        print_system_temporal_block(analyses, system, f"6.{idx}")

    print_separator("7. YEAR RECOVERY AUDIT")
    print("\n### 7.1 Publish Year Recovery Sources (full corpus before strict filter)\n")
    rows = [[src, cnt, f"{cnt / len(enriched) * 100:.1f}%"] for src, cnt in recovery_stats.most_common()]
    print_table(["Source", "Count", "Pct of all analyses"], rows)
    print("\n### 7.2 Strict Filter Accounting\n")
    print_table(
        ["Bucket", "Count"],
        [
            ["Loaded YAML analyses", len(all_analyses)],
            ["Kept (2016-2025 after recovery)", total],
            ["Excluded < 2016", excluded_pre2016],
            ["Excluded > 2025", excluded_post2025],
            ["Excluded unresolved year", excluded_unresolved],
        ],
    )

    print_separator("8. STATIC OVERVIEW (STRICT SAMPLE)")
    print_distribution(Counter(item.get("sync_error", "Unknown") for item in analyses), total, "8.1 Sync Error (overall)")
    print_distribution(Counter(item.get("primitive_category", "Unknown") for item in analyses), total, "8.2 Primitive Category (overall)")
    print_distribution(Counter(item.get("vulnerability_type", "Unknown") for item in analyses), total, "8.3 Vulnerability Type (overall)")
    print_distribution(Counter(item.get("fix_strategy", "Unknown") for item in analyses), total, "8.4 Fix Strategy (overall)")

    write_temporal_conclusions(analyses, total)
    write_per_system_temporal_conclusions(analyses)

    print("\n" + "=" * 88)
    print(" END OF STATISTICS REPORT (STRICT 2016-2025, TEMPORAL + PER-SYSTEM)")
    print("=" * 88)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()

    all_analyses = load_all_analyses()
    enriched = enrich_with_years(all_analyses)
    analyses, filter_stats = filter_strict_range(enriched, YEAR_START, YEAR_END)

    buffer = io.StringIO()
    with redirect_stdout(buffer):
        generate_report(all_analyses, enriched, analyses, filter_stats)
    report = buffer.getvalue()

    print(report, end="")
    args.output.write_text(report, encoding="utf-8")
    print(f"\nWrote report to {args.output}", file=sys.stderr)


if __name__ == "__main__":
    main()
