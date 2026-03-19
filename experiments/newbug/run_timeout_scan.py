#!/usr/bin/env python3
"""
只扫描之前超时的模块
"""
import subprocess
import sys
import json
import time
from pathlib import Path
from datetime import datetime
import shutil

PROJECT_ROOT = Path("/home/ConCord")
LINUX_GIT = PROJECT_ROOT / "targets" / "linux.git"
SPECS_DIR = PROJECT_ROOT / "experiments" / "recall" / "linux_kernel" / "specs"
OUTPUT_BASE = PROJECT_ROOT / "experiments" / "newbug" / "results"

SPECS = [
    SPECS_DIR / "q1_cyclic_delayed_work_uaf.concord",
    SPECS_DIR / "q2_timer_remove_uaf.concord",
    SPECS_DIR / "q3_workqueue_lifecycle_uaf.concord",
    SPECS_DIR / "q4_missing_rcu_protection.concord",
    SPECS_DIR / "q5_missing_srcu_protection.concord",
    SPECS_DIR / "q7_sleep_in_atomic.concord",
    SPECS_DIR / "q8_nmi_context_lock.concord",
    SPECS_DIR / "q9_memory_visibility.concord",
    SPECS_DIR / "q10_lock_coverage_missing.concord",
    SPECS_DIR / "q11_disconnect_resume_race.concord",
    SPECS_DIR / "q12_runtime_pm_barrier.concord",
    SPECS_DIR / "q13_waitqueue_lifecycle.concord",
    SPECS_DIR / "q14_deadlock_retry_uaf.concord",
]

# 只扫描之前超时的模块
TIMEOUT_TARGETS = [
    "drivers/pci/hotplug",
    "drivers/firewire",
    "drivers/gpu/host1x",
    "drivers/video/fbdev/omap2/omapfb/dss",
    "drivers/thunderbolt",
]


def run_one(target_rel: str, output_dir: Path, skip_c2graph: bool = False) -> dict:
    target_path = LINUX_GIT / target_rel
    tag = target_rel.replace("/", "_")

    result = {
        "target": target_rel,
        "status": "pending",
        "findings": 0,
        "paths_found": 0,
        "time_s": 0.0,
        "error": None,
        "specs_used": [s.name for s in SPECS],
    }

    if not target_path.exists():
        result["status"] = "skipped"
        result["error"] = f"Path not found: {target_path}"
        return result

    cmd = [
        sys.executable,
        str(PROJECT_ROOT / "concord" / "main.py"),
        "--target", str(target_path),
    ]

    for spec in SPECS:
        if spec.exists():
            cmd.extend(["--spec", str(spec)])

    if skip_c2graph:
        cmd.append("--skip-c2graph")
    
    out_dir = output_dir / tag
    out_dir.mkdir(parents=True, exist_ok=True)

    env = {
        "PATH": "/root/miniconda3/envs/llm4con/bin:" + subprocess.os.environ.get("PATH", ""),
        "PYTHONPATH": str(PROJECT_ROOT),
        "CONCORD_OUTPUT_DIR": str(out_dir),
    }

    t0 = time.perf_counter()
    try:
        proc = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=1800,  # 30 分钟超时
            env=env,
            cwd=str(PROJECT_ROOT),
        )
        result["time_s"] = time.perf_counter() - t0

        if proc.returncode == 0:
            result["status"] = "success"
        else:
            result["status"] = "error"
            result["error"] = proc.stderr[:500] if proc.stderr else "Unknown error"

        for line in proc.stdout.split("\n"):
            if "Found" in line and "violations" in line:
                try:
                    num = int(line.split("Found")[1].split("violations")[0].strip())
                    result["findings"] += num
                except:
                    pass
            if "paths found" in line.lower():
                try:
                    num = int(line.split(":")[1].strip())
                    result["paths_found"] = num
                except:
                    pass

        with open(out_dir / "run_log.txt", "w") as f:
            f.write(f"Command: {' '.join(cmd)}\n")
            f.write(f"Return code: {proc.returncode}\n")
            f.write(f"Time: {result['time_s']:.2f}s\n")
            f.write(f"Findings: {result['findings']}\n")
            f.write(f"Paths: {result['paths_found']}\n")
            f.write(f"\n{'='*80}\nSTDOUT\n{'='*80}\n")
            f.write(proc.stdout)
            f.write(f"\n{'='*80}\nSTDERR\n{'='*80}\n")
            f.write(proc.stderr)

        report_file = out_dir / "report.json"
        if report_file.exists():
            with open(report_file) as rf:
                report = json.load(rf)
                result["report_total"] = report.get("total", 0)
                result["bugs"] = report.get("bugs", [])

    except subprocess.TimeoutExpired:
        result["status"] = "timeout"
        result["error"] = "Timeout 1800s"
        result["time_s"] = 1800.0
    except Exception as e:
        result["status"] = "error"
        result["error"] = str(e)
        result["time_s"] = time.perf_counter() - t0

    return result


def main():
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--skip-c2graph", action="store_true")
    args = parser.parse_args()

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_dir = OUTPUT_BASE / f"timeout_scan_{timestamp}"
    output_dir.mkdir(parents=True, exist_ok=True)

    scan_meta = {
        "timestamp": timestamp,
        "specs_count": len([s for s in SPECS if s.exists()]),
        "targets": TIMEOUT_TARGETS,
    }

    print("=" * 70)
    print(f"ConCord Timeout Module Scan")
    print(f"Output: {output_dir}")
    print(f"Specs: {scan_meta['specs_count']}")
    print(f"Targets: {len(TIMEOUT_TARGETS)} (previously timed out)")
    print(f"Timeout: 1800s (30 minutes)")
    print("=" * 70)
    print()

    results = []
    for i, tgt in enumerate(TIMEOUT_TARGETS, 1):
        print(f"[{i}/{len(TIMEOUT_TARGETS)}] {tgt}")
        r = run_one(tgt, output_dir, skip_c2graph=args.skip_c2graph)
        results.append(r)

        icon = {"success": "+", "error": "X", "skipped": "O", "timeout": "T"}.get(r["status"], "?")
        bugs_count = r.get("report_total", r["findings"])
        print(f"  [{icon}] {r['status']} | bugs={bugs_count} paths={r['paths_found']} | {r['time_s']:.1f}s")
        if r.get("error"):
            print(f"  ERR: {r['error'][:120]}")
        print()

    # Summary
    print("=" * 70)
    print("SUMMARY")
    print("=" * 70)
    total_bugs = 0
    for r in results:
        bugs_count = r.get("report_total", r["findings"])
        total_bugs += bugs_count
        print(f"  {r['target']:50s} {r['status']:10s} bugs={bugs_count:4d}")

    print()
    print(f"Total bugs: {total_bugs}")
    print(f"Total time: {sum(r['time_s'] for r in results):.1f}s")

    scan_meta["results"] = results
    scan_meta["total_bugs"] = total_bugs
    scan_meta["total_time_s"] = sum(r['time_s'] for r in results)

    with open(output_dir / "scan_results.json", "w") as f:
        json.dump(scan_meta, f, indent=2, ensure_ascii=False)

    with open(output_dir / "SUMMARY.md", "w") as f:
        f.write(f"# ConCord Timeout Module Scan Results\n\n")
        f.write(f"- **Timestamp**: {timestamp}\n")
        f.write(f"- **Targets**: {len(TIMEOUT_TARGETS)} (previously timed out)\n")
        f.write(f"- **Total Bugs**: {total_bugs}\n")
        f.write(f"- **Total Time**: {scan_meta['total_time_s']:.1f}s\n\n")
        f.write(f"## Results\n\n")
        f.write(f"| Target | Status | Bugs | Time |\n")
        f.write(f"|--------|--------|------|------|\n")
        for r in results:
            bugs_count = r.get("report_total", r["findings"])
            f.write(f"| {r['target']} | {r['status']} | {bugs_count} | {r['time_s']:.1f}s |\n")

    print(f"\nResults saved to: {output_dir}")


if __name__ == "__main__":
    main()
