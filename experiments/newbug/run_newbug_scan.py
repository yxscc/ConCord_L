#!/usr/bin/env python3
"""
New Bug Scan: 在老旧/低维护驱动模块上批量检测并发漏洞。
每个模块一次加载 topology + 全部 spec，减少 C2Graph 构建次数。
结果按时间戳存档，便于追溯。
"""
import os
import sys
import json
import time
import shutil
import subprocess
from pathlib import Path
from datetime import datetime
from dataclasses import dataclass, field
from typing import List, Optional

PROJECT_ROOT = Path("/home/ConCord")
LINUX_GIT = PROJECT_ROOT / "targets" / "linux.git"
SPECS_DIR = PROJECT_ROOT / "experiments" / "recall" / "linux_kernel" / "specs"
OUTPUT_BASE = PROJECT_ROOT / "experiments" / "newbug" / "results"

TOPOLOGY = SPECS_DIR / "linux_kernel_topology.concord"

# 使用 13 个 spec 进行检测
# 注：q6_lock_order_violation 暂时移除，因为无法准确判断锁顺序是否真正反转
SPECS = [
    SPECS_DIR / "q1_cyclic_delayed_work_uaf.concord",
    SPECS_DIR / "q2_timer_remove_uaf.concord",
    SPECS_DIR / "q3_workqueue_lifecycle_uaf.concord",
    SPECS_DIR / "q4_missing_rcu_protection.concord",
    SPECS_DIR / "q5_missing_srcu_protection.concord",
    # SPECS_DIR / "q6_lock_order_violation.concord",  # 暂时禁用：误报率高
    SPECS_DIR / "q7_sleep_in_atomic.concord",
    SPECS_DIR / "q8_nmi_context_lock.concord",
    SPECS_DIR / "q9_memory_visibility.concord",
    SPECS_DIR / "q10_lock_coverage_missing.concord",
    SPECS_DIR / "q11_disconnect_resume_race.concord",
    SPECS_DIR / "q12_runtime_pm_barrier.concord",
    SPECS_DIR / "q13_waitqueue_lifecycle.concord",
    SPECS_DIR / "q14_deadlock_retry_uaf.concord",
]

TARGETS = [
    "drivers/pci/hotplug",
    "drivers/firewire",
    "drivers/scsi/bnx2fc",
    "drivers/scsi/fcoe",
    "drivers/gpu/host1x",
    "drivers/pci/endpoint/functions",
    "drivers/video/fbdev/omap2/omapfb/dss",
    "drivers/video/fbdev/omap2/omapfb/displays",
    "drivers/usb/host/ehci-platform.c",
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
        "-t", str(target_path),
        "--spec", str(TOPOLOGY),
    ]
    for spec in SPECS:
        if spec.exists():
            cmd += ["--spec", str(spec)]

    if skip_c2graph:
        cmd.append("--skip-c2graph")

    env = os.environ.copy()
    env["LLM_EVAL"] = "0"
    env["PYTHONUNBUFFERED"] = "1"

    out_dir = output_dir / tag
    out_dir.mkdir(parents=True, exist_ok=True)
    env["CONCORD_OUTPUT_DIR"] = str(out_dir)

    print(f"  Running: {target_rel} ...")
    t0 = time.perf_counter()

    try:
        proc = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=1800,  # 增加超时时间到 30 分钟
            env=env,
            cwd=str(PROJECT_ROOT),
        )
        result["time_s"] = time.perf_counter() - t0

        for line in proc.stdout.split("\n"):
            if line.strip().startswith("[Path]"):
                result["paths_found"] += 1
            if "Found" in line and "violations" in line:
                try:
                    num = int(line.split("Found")[1].split("violations")[0].strip())
                    result["findings"] += num
                except:
                    pass

        result["status"] = "success" if proc.returncode == 0 else "error"
        if proc.returncode != 0:
            result["error"] = (proc.stderr or "")[-500:]

        with open(out_dir / "output.txt", "w") as f:
            f.write(f"Target: {target_rel}\n")
            f.write(f"Specs: {[s.name for s in SPECS]}\n")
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
    parser = argparse.ArgumentParser(description="ConCord New Bug Scanner - 使用全部 spec 扫描 Linux 内核模块")
    parser.add_argument("--skip-c2graph", action="store_true", help="跳过 C2Graph 构建（使用缓存）")
    parser.add_argument("--target", type=str, help="只扫描包含此字符串的目标")
    parser.add_argument("--limit", type=int, help="限制扫描目标数量")
    parser.add_argument("--output-dir", type=str, help="指定输出目录（默认按时间戳创建）")
    args = parser.parse_args()

    # 创建带时间戳的输出目录
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    if args.output_dir:
        output_dir = Path(args.output_dir)
    else:
        output_dir = OUTPUT_BASE / f"scan_{timestamp}"
    output_dir.mkdir(parents=True, exist_ok=True)

    # 创建 latest 软链接
    latest_link = OUTPUT_BASE / "latest"
    if latest_link.is_symlink():
        latest_link.unlink()
    elif latest_link.exists():
        shutil.rmtree(latest_link)
    latest_link.symlink_to(output_dir.name)

    targets = TARGETS
    if args.target:
        targets = [t for t in targets if args.target in t]
    if args.limit:
        targets = targets[:args.limit]

    # 记录扫描元数据
    scan_meta = {
        "timestamp": timestamp,
        "output_dir": str(output_dir),
        "specs": [s.name for s in SPECS if s.exists()],
        "specs_count": len([s for s in SPECS if s.exists()]),
        "targets": targets,
        "targets_count": len(targets),
    }

    print("=" * 70)
    print(f"ConCord New Bug Scanner")
    print("=" * 70)
    print(f"Timestamp: {timestamp}")
    print(f"Output: {output_dir}")
    print(f"Specs: {scan_meta['specs_count']} patterns")
    for s in SPECS:
        if s.exists():
            print(f"  - {s.name}")
    print(f"Targets: {len(targets)}")
    print("=" * 70)
    print()

    results = []
    for i, tgt in enumerate(targets, 1):
        print(f"[{i}/{len(targets)}] {tgt}")
        r = run_one(tgt, output_dir, skip_c2graph=args.skip_c2graph)
        results.append(r)

        icon = {"success": "+", "error": "X", "skipped": "O", "timeout": "T"}.get(r["status"], "?")
        # 优先使用聚合后的数量 (report_total)，否则用原始 findings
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
    findings_by_status = {"success": 0, "error": 0, "skipped": 0, "timeout": 0}
    for r in results:
        # 优先使用聚合后的数量
        bugs_count = r.get("report_total", r["findings"])
        total_bugs += bugs_count
        findings_by_status[r["status"]] = findings_by_status.get(r["status"], 0) + 1
        print(f"  {r['target']:50s} {r['status']:10s} bugs={bugs_count:4d}")

    print()
    print(f"Status: success={findings_by_status['success']} error={findings_by_status['error']} "
          f"skipped={findings_by_status['skipped']} timeout={findings_by_status['timeout']}")
    print(f"Total bugs: {total_bugs}")
    print(f"Total time: {sum(r['time_s'] for r in results):.1f}s")

    # 保存结果
    scan_meta["results"] = results
    scan_meta["total_bugs"] = total_bugs
    scan_meta["total_time_s"] = sum(r['time_s'] for r in results)
    scan_meta["status_summary"] = findings_by_status

    with open(output_dir / "scan_results.json", "w") as f:
        json.dump(scan_meta, f, indent=2, ensure_ascii=False)

    # 生成简洁的 summary 文件
    with open(output_dir / "SUMMARY.md", "w") as f:
        f.write(f"# ConCord Scan Results\n\n")
        f.write(f"- **Timestamp**: {timestamp}\n")
        f.write(f"- **Specs Used**: {scan_meta['specs_count']}\n")
        f.write(f"- **Targets Scanned**: {len(targets)}\n")
        f.write(f"- **Total Bugs**: {total_bugs}\n")
        f.write(f"- **Total Time**: {scan_meta['total_time_s']:.1f}s\n\n")
        f.write(f"## Specs\n\n")
        for s in SPECS:
            if s.exists():
                f.write(f"- {s.name}\n")
        f.write(f"\n## Results by Target\n\n")
        f.write(f"| Target | Status | Bugs | Time |\n")
        f.write(f"|--------|--------|------|------|\n")
        for r in results:
            bugs_count = r.get("report_total", r["findings"])
            f.write(f"| {r['target']} | {r['status']} | {bugs_count} | {r['time_s']:.1f}s |\n")

    print(f"\nResults saved to:")
    print(f"  - {output_dir / 'scan_results.json'}")
    print(f"  - {output_dir / 'SUMMARY.md'}")
    print(f"  - {OUTPUT_BASE / 'latest'} -> {output_dir.name}")


if __name__ == "__main__":
    main()
