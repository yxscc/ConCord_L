#!/usr/bin/env python3
"""Reproduce Section 5.1 DSL Specification Scale and Tables 8, 9, and 10 from the Evaluation (Section 5) of the paper."""

import json
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parent
sys.path.insert(0, str(REPO_ROOT))

from concord.protocol.dsl import Parser  # noqa: E402


def main() -> None:
    print("=" * 90)
    print("Section 5.1: Unified DSL Specification Libraries Scale Summary")
    print("=" * 90)
    print(f"{'Library':18s} | {'System':10s} | {'Topology Decls':>14s} | {'Pattern Queries':>15s} | {'Statements':>10s} | {'LoC':>6s}")
    print("-" * 90)
    tot_top, tot_pat, tot_semi, tot_loc = 0, 0, 0, 0
    for sys_dir, lib_name, sys_lbl in [
        ("Linux", "LinuxUnified", "Linux"),
        ("MySQL", "MySQLUnified", "MySQL"),
        ("Mozilla", "MozillaUnified", "Firefox"),
    ]:
        p = REPO_ROOT / "specs" / sys_dir / "library.concord"
        txt = p.read_text(encoding="utf-8")
        parser = Parser()
        spec = parser.parse(txt)
        n_top = sum(len(prims) for prims in spec.topologies.values())
        n_pat = len(spec.patterns)
        n_semi = sum(1 for tok, _ in parser.tokens if tok == ";")
        n_loc = len(txt.splitlines())
        tot_top += n_top
        tot_pat += n_pat
        tot_semi += n_semi
        tot_loc += n_loc
        print(f"{lib_name:18s} | {sys_lbl:10s} | {n_top:14d} | {n_pat:15d} | {n_semi:10d} | {n_loc:6d}")
    print("-" * 90)
    print(f"{'Total':18s} | {'All 3':10s} | {tot_top:14d} | {tot_pat:15d} | {tot_semi:10d} | {tot_loc:6d}\n")

    bench = json.loads((HERE / "benchmark_90_bugs.json").read_text(encoding="utf-8"))
    concord_reps = json.loads((HERE / "results/concord_evaluated_reports.json").read_text(encoding="utf-8"))
    base_reps = json.loads((HERE / "results/baseline_evaluated_reports.json").read_text(encoding="utf-8"))

    scopes = {
        "Linux_Concurrency_UAF_35": {b["case_id"] for b in bench if b["scopes"]["Linux_Concurrency_UAF_35"]},
        "CPP_Data_Races_19": {b["case_id"] for b in bench if b["scopes"]["CPP_Data_Races_19"]},
        "Memory_Lifetime_42": {b["case_id"] for b in bench if b["scopes"]["Memory_Lifetime_42"]},
        "All_Benchmark_Bugs_90": {b["case_id"] for b in bench},
    }

    def eval_concord(cfg: str, cset: set[str]):
        b = [r for r in concord_reps if r["config"] == cfg and r["phase"] == "before" and r["case_id"] in cset]
        a = [r for r in concord_reps if r["config"] == cfg and r["phase"] == "after" and r["case_id"] in cset]
        tp = sum(1 for r in b if r["gt_label"] == "TP")
        hits = {r["case_id"] for r in b if r["gt_label"] == "TP"}
        after_alarm_cases = {r["case_id"] for r in a}
        silenced = {cid for cid in hits if cid not in after_alarm_cases}
        alarm_free = cset - after_alarm_cases
        return {
            "cases": len(cset),
            "hits": len(hits),
            "recall_pct": 100.0 * len(hits) / len(cset) if cset else 0.0,
            "pre_reports": len(b),
            "tp": tp,
            "prec_pct": 100.0 * tp / len(b) if b else 0.0,
            "post_reports": len(a),
            "silenced": len(silenced),
            "silenced_pct": 100.0 * len(silenced) / len(hits) if hits else 0.0,
            "alarm_free": len(alarm_free),
            "alarm_free_pct": 100.0 * len(alarm_free) / len(cset) if cset else 0.0,
        }

    def eval_baseline(method: str, scope_key: str):
        cset = scopes[scope_key]
        b = [r for r in base_reps if r["method"] == method and r["target_scope"] == scope_key]
        tp = sum(1 for r in b if r["gt_label"] == "TP")
        hits = {r["case_id"] for r in b if r["gt_label"] == "TP"}
        return {
            "cases": len(cset),
            "hits": len(hits),
            "recall_pct": 100.0 * len(hits) / len(cset) if cset else 0.0,
            "pre_reports": len(b),
            "tp": tp,
            "prec_pct": 100.0 * tp / len(b) if b else 0.0,
        }

    print("=" * 90)
    print("Table 8 (tab:eval_main): RQ4 Effectiveness comparison on target scopes")
    print("=" * 90)
    print(f"{'Target Scope':35s} | {'Method':14s} | {'Recall':>14s} | {'Reports':>8s} | {'Precision':>16s}")
    print("-" * 90)
    for scope_label, scope_key, base_name, base_disp in [
        ("Linux Concurrency UAF (35 cases)", "Linux_Concurrency_UAF_35", "UAFX", "UAFX"),
        ("C++ Data Races (19 cases)", "CPP_Data_Races_19", "Infer_RacerD", "Infer RacerD"),
        ("C/C++ Memory Lifetime (42 cases)", "Memory_Lifetime_42", "Infer_Pulse", "Infer Pulse"),
        ("All Benchmark Bugs (90 cases)", "All_Benchmark_Bugs_90", "Codex", "Codex"),
    ]:
        br = eval_baseline(base_name, scope_key)
        cr = eval_concord("Full-T", scopes[scope_key])
        b_rec = f"{br['hits']}/{br['cases']} ({br['recall_pct']:.1f}%)"
        b_prc = f"{br['tp']}/{br['pre_reports']} ({br['prec_pct']:.1f}%)"
        c_rec = f"{cr['hits']}/{cr['cases']} ({cr['recall_pct']:.1f}%)"
        c_prc = f"{cr['tp']}/{cr['pre_reports']} ({cr['prec_pct']:.1f}%)"
        print(f"{scope_label:35s} | {base_disp:14s} | {b_rec:>14s} | {br['pre_reports']:8d} | {b_prc:>16s}")
        print(f"{'':35s} | {'ConGQL':14s} | {c_rec:>14s} | {cr['pre_reports']:8d} | {c_prc:>16s}")
        print("-" * 90)
    print()

    print("=" * 96)
    print("Table 9 (tab:eval_ablation): RQ5 Ablation results on 90 paired pre/post-patch cases (180 versions)")
    print("=" * 96)
    print(f"{'Config.':10s} | {'Pre Recall':>14s} | {'Pre Rep.':>8s} | {'Pre Precision':>16s} | {'Post Rep.':>9s} | {'Silenced':>14s} | {'Alarm-Free':>14s}")
    print("-" * 96)
    all90 = scopes["All_Benchmark_Bugs_90"]
    for cfg in ("Full-T", "Basic-T", "No-Sync"):
        r = eval_concord(cfg, all90)
        rec_s = f"{r['hits']}/{r['cases']} ({r['recall_pct']:.1f}%)"
        prc_s = f"{r['tp']}/{r['pre_reports']} ({r['prec_pct']:.1f}%)"
        sil_s = f"{r['silenced']}/{r['hits']} ({r['silenced_pct']:.1f}%)"
        af_s = f"{r['alarm_free']}/{r['cases']} ({r['alarm_free_pct']:.1f}%)"
        print(f"{cfg:10s} | {rec_s:>14s} | {r['pre_reports']:8d} | {prc_s:>16s} | {r['post_reports']:9d} | {sil_s:>14s} | {af_s:>14s}")
    print()

    print("=" * 90)
    print("Table 10 (tab:eval_effort_perf): RQ6 Code scale and checking time across 90 pre-patch cases")
    print("=" * 90)
    print(f"{'System':16s} | {'Cases':>6s} | {'TUs':>5s} | {'LoC':>8s} | {'Median (s)':>10s} | {'Mean (s)':>9s} | {'Total (s)':>10s}")
    print("-" * 90)
    for sys_lbl in ("Linux", "MySQL", "Firefox"):
        sub = [b for b in bench if b["system"] == sys_lbl]
        n_cases = len(sub)
        n_tus = sum(b["pre_patch_tus"] for b in sub)
        n_loc = sum(b["pre_patch_loc"] for b in sub)
        times = [b["checking_time_seconds"]["pre_patch"] for b in sub]
        loc_s = f"{n_loc / 1000.0:.1f}K"
        print(f"{sys_lbl:16s} | {n_cases:6d} | {n_tus:5d} | {loc_s:>8s} | {statistics.median(times):10.1f} | {statistics.mean(times):9.1f} | {sum(times):10.1f}")
    print("-" * 90)
    all_tus = sum(b["pre_patch_tus"] for b in bench)
    all_loc = sum(b["pre_patch_loc"] for b in bench)
    all_pre_times = [b["checking_time_seconds"]["pre_patch"] for b in bench]
    all_180_total = sum(b["checking_time_seconds"]["pre_patch"] + b["checking_time_seconds"]["post_patch"] for b in bench)
    print(f"{'Total / Overall':16s} | {len(bench):6d} | {all_tus:5d} | {f'{all_loc / 1000.0:.1f}K':>8s} | {statistics.median(all_pre_times):10.1f} | {statistics.mean(all_pre_times):9.1f} | {sum(all_pre_times):10.1f}")
    print(f"All 180 paired versions total checking time: {all_180_total:.1f} s")


if __name__ == "__main__":
    main()
