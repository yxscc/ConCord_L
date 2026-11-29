#!/usr/bin/env python3
"""Reproduce Tables 2, 3, 4, 5, and 6 from the Empirical Study (Section 3) of the paper."""

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA_FILE = HERE / "dataset_1069.json"


def fmt(cnt: int, tot: int) -> str:
    pct = 100.0 * cnt / tot if tot else 0.0
    return f"{cnt:4d} ({pct:4.1f}%)"


def main() -> None:
    rows = json.loads(DATA_FILE.read_text(encoding="utf-8"))
    by_sys = {
        "Linux": [r for r in rows if r["system"] == "Linux"],
        "Firefox": [r for r in rows if r["system"] == "Firefox"],
        "MySQL": [r for r in rows if r["system"] == "MySQL"],
        "Total": rows,
    }

    print("=" * 84)
    print("Table 2: Overview of studied systems and dataset filtering stages (2016-2025)")
    print("=" * 84)
    print(f"{'System':10s} | {'Domain':12s} | {'Initial':>7s} | {'Patched':>7s} | {'Valid.':>7s} | {'Final':>7s}")
    print("-" * 84)
    t2_meta = [
        ("Linux", "OS Kernel", 1807, 1512, 1119, len(by_sys["Linux"])),
        ("MySQL", "Database", 339, 310, 163, len(by_sys["MySQL"])),
        ("Firefox", "Browser", 841, 609, 74, len(by_sys["Firefox"])),
    ]
    for s, dom, ini, pat, val, fin in t2_meta:
        print(f"{s:10s} | {dom:12s} | {ini:7d} | {pat:7d} | {val:7d} | {fin:7d}")
    print("-" * 84)
    print(f"{'Total':10s} | {'--':12s} | {2987:7d} | {2431:7d} | {1356:7d} | {len(rows):7d}\n")

    print("=" * 84)
    print("Table 3: Distribution of primary synchronization mechanisms, implementations,")
    print("         and multi-mechanism coexistence (RQ1)")
    print("=" * 84)
    print(f"{'Primary Mechanism (RQ1)':30s} | {'Linux':>13s} | {'Firefox':>13s} | {'MySQL':>13s} | {'Total':>13s}")
    print("-" * 84)
    mech_order = [
        "Explicit Lock",
        "State Flag",
        "Reference Count",
        "RCU",
        "Access Marker",
        "Async Task Control",
        "Atomic Operation",
        "Execution Context Control",
        "Wait / Notify",
        "Memory Barrier",
    ]
    for m in mech_order:
        vals = [fmt(sum(1 for r in by_sys[s] if r["primary_mechanism"] == m), len(by_sys[s])) for s in ("Linux", "Firefox", "MySQL", "Total")]
        print(f"{m:30s} | {vals[0]:>13s} | {vals[1]:>13s} | {vals[2]:>13s} | {vals[3]:>13s}")
    print("-" * 84)
    for form in ("Standard API", "Ad-Hoc Variable"):
        vals = [fmt(sum(1 for r in by_sys[s] if r["implementation_form"] == form), len(by_sys[s])) for s in ("Linux", "Firefox", "MySQL", "Total")]
        label = f"Impl: {form}"
        print(f"{label:30s} | {vals[0]:>13s} | {vals[1]:>13s} | {vals[2]:>13s} | {vals[3]:>13s}")
    print("-" * 84)
    vals_pre2 = [fmt(sum(1 for r in by_sys[s] if r["pre_fix_mechanism_count"] >= 2), len(by_sys[s])) for s in ("Linux", "Firefox", "MySQL", "Total")]
    vals_post2 = [fmt(sum(1 for r in by_sys[s] if r["post_fix_mechanism_count"] >= 2), len(by_sys[s])) for s in ("Linux", "Firefox", "MySQL", "Total")]
    vals_lock = [fmt(sum(1 for r in by_sys[s] if r["pre_fix_has_explicit_lock"]), len(by_sys[s])) for s in ("Linux", "Firefox", "MySQL", "Total")]
    vals_nonlock_of_lock = [
        fmt(
            sum(1 for r in by_sys[s] if r["pre_fix_non_lock_primary_with_lock"]),
            sum(1 for r in by_sys[s] if r["pre_fix_has_explicit_lock"]),
        )
        for s in ("Linux", "Firefox", "MySQL", "Total")
    ]
    print(f"{'Pre-fix: >=2 Mechanism Types':30s} | {vals_pre2[0]:>13s} | {vals_pre2[1]:>13s} | {vals_pre2[2]:>13s} | {vals_pre2[3]:>13s}")
    print(f"{'Post-fix: >=2 Mechanism Types':30s} | {vals_post2[0]:>13s} | {vals_post2[1]:>13s} | {vals_post2[2]:>13s} | {vals_post2[3]:>13s}")
    print(f"{'Pre-fix: Has Explicit Lock':30s} | {vals_lock[0]:>13s} | {vals_lock[1]:>13s} | {vals_lock[2]:>13s} | {vals_lock[3]:>13s}")
    print(f"{'  of which Non-Lock Primary':30s} | {vals_nonlock_of_lock[0]:>13s} | {vals_nonlock_of_lock[1]:>13s} | {vals_nonlock_of_lock[2]:>13s} | {vals_nonlock_of_lock[3]:>13s}\n")

    print("=" * 100)
    print("Table 4: Breakdown of concurrency bug patterns across primary synchronization mechanisms (RQ2)")
    print("=" * 100)
    pats = ["Order Violation", "Atomicity Violation", "Data Race", "Deadlock", "Other"]
    pat_totals = {p: sum(1 for r in rows if r["bug_pattern"] == p) for p in pats}
    print(f"{'Mechanism':26s} | {'Order':>12s} | {'Atom.':>12s} | {'Race':>12s} | {'Deadlock':>12s} | {'Other':>12s} | {'Total':>12s}")
    print("-" * 100)
    for m in mech_order:
        cells = [fmt(sum(1 for r in rows if r["primary_mechanism"] == m and r["bug_pattern"] == p), pat_totals[p]) for p in pats]
        tot_m = fmt(sum(1 for r in rows if r["primary_mechanism"] == m), len(rows))
        print(f"{m:26s} | {cells[0]:>12s} | {cells[1]:>12s} | {cells[2]:>12s} | {cells[3]:>12s} | {cells[4]:>12s} | {tot_m:>12s}")
    print("-" * 100)
    tot_cells = [fmt(pat_totals[p], len(rows)) for p in pats]
    print(f"{'Total':26s} | {tot_cells[0]:>12s} | {tot_cells[1]:>12s} | {tot_cells[2]:>12s} | {tot_cells[3]:>12s} | {tot_cells[4]:>12s} | {len(rows):12d}\n")

    print("=" * 84)
    print("Table 5: Mapping from the 10 synchronization mechanism categories to the 4 forms")
    print("=" * 84)
    t5_map = [
        ("Explicit Lock", "No", "Yes (Exclusion)", "No", "No"),
        ("State Flag", "No", "No", "Yes", "No"),
        ("Reference Count", "No", "Yes (Lease)", "No", "No"),
        ("RCU", "Yes", "Yes (Lease)", "No", "Yes"),
        ("Access Marker", "No", "No", "No", "Yes"),
        ("Async Task Control", "Yes", "No", "No", "No"),
        ("Atomic Operation", "No", "No", "No", "Yes"),
        ("Execution Context Control", "No", "Yes (Ctx. Excl.)", "No", "No"),
        ("Wait / Notify", "Yes", "No", "Yes", "No"),
        ("Memory Barrier", "Hardware-level ordering only", "-", "-", "-"),
    ]
    print(f"{'Mechanism (N, %)':35s} | {'Ordering':10s} | {'Protection':16s} | {'Guard':6s} | {'Atomicity':9s}")
    print("-" * 84)
    for m, ord_v, prot_v, grd_v, atm_v in t5_map:
        cnt = sum(1 for r in rows if r["primary_mechanism"] == m)
        pct = 100.0 * cnt / len(rows)
        mlbl = f"{m} ({cnt}, {pct:.1f}%)"
        print(f"{mlbl:35s} | {ord_v:10s} | {prot_v:16s} | {grd_v:6s} | {atm_v:9s}")
    print()

    print("=" * 84)
    print("Table 6: Distribution of concrete repair actions, paradigm shifts, and scope (RQ3)")
    print("=" * 84)
    print(f"{'Repair Action & Scope (RQ3)':30s} | {'Linux':>13s} | {'Firefox':>13s} | {'MySQL':>13s} | {'Total':>13s}")
    print("-" * 84)
    rep_order = [
        "Add/Remove Sync Call",
        "Update State/Refcount Logic",
        "Adjust Protection Boundary",
        "Replace Primitive Variant",
        "Isolate Thread/Local Copy",
        "Reorder Non-Sync Statements",
        "Fix Sync Target Object",
    ]
    for rep in rep_order:
        vals = [fmt(sum(1 for r in by_sys[s] if r["repair_action"] == rep), len(by_sys[s])) for s in ("Linux", "Firefox", "MySQL", "Total")]
        print(f"{rep:30s} | {vals[0]:>13s} | {vals[1]:>13s} | {vals[2]:>13s} | {vals[3]:>13s}")
    print("-" * 84)
    for ps_val, ps_lbl in [(False, "Paradigm Shift: No"), (True, "Paradigm Shift: Yes")]:
        vals = [fmt(sum(1 for r in by_sys[s] if r["paradigm_shift"] is ps_val), len(by_sys[s])) for s in ("Linux", "Firefox", "MySQL", "Total")]
        print(f"{ps_lbl:30s} | {vals[0]:>13s} | {vals[1]:>13s} | {vals[2]:>13s} | {vals[3]:>13s}")
    print("-" * 84)
    for sc in ("Single Function", "Multi-Function / File"):
        vals = [fmt(sum(1 for r in by_sys[s] if r["fix_scope"] == sc), len(by_sys[s])) for s in ("Linux", "Firefox", "MySQL", "Total")]
        lbl = f"Scope: {sc}"
        print(f"{lbl:30s} | {vals[0]:>13s} | {vals[1]:>13s} | {vals[2]:>13s} | {vals[3]:>13s}")
    vals_mf_nops = [
        fmt(
            sum(1 for r in by_sys[s] if r["fix_scope"] == "Multi-Function / File" and not r["paradigm_shift"]),
            sum(1 for r in by_sys[s] if r["fix_scope"] == "Multi-Function / File"),
        )
        for s in ("Linux", "Firefox", "MySQL", "Total")
    ]
    print(f"{'  of which No Paradigm Shift':30s} | {vals_mf_nops[0]:>13s} | {vals_mf_nops[1]:>13s} | {vals_mf_nops[2]:>13s} | {vals_mf_nops[3]:>13s}")


if __name__ == "__main__":
    main()
