#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Linux Kernel 并发漏洞检测脚本

功能：
1. 针对 28 个 Linux 内核并发漏洞进行模块级检测
2. 使用 ConCord v4 DSL 进行分析
3. 串行执行（C2Graph 不支持并行）
4. 禁用 LLM 输出以减少日志噪音

用法：
    python3 run_detection.py [--dry-run] [--skip-c2graph] [--cve CVE-ID]
"""

import os
import sys
import json
import time
import argparse
import subprocess
from pathlib import Path
from dataclasses import dataclass
from typing import Optional

# 项目根目录
PROJECT_ROOT = Path("/home/ConCord")
LINUX_GIT = PROJECT_ROOT / "targets" / "linux.git"
SPECS_DIR = PROJECT_ROOT / "experiments" / "recall" / "linux_kernel" / "specs"
OUTPUT_DIR = PROJECT_ROOT / "experiments" / "recall" / "linux_kernel" / "detection_results"
CVE_REPORTS_DIR = PROJECT_ROOT / "concurrency_cve_reports" / "linux_kernel"


@dataclass
class CVETarget:
    """CVE 检测目标"""
    cve_id: str
    query_id: str
    module_path: str  # 相对于 linux.git 的路径
    description: str


# CVE -> 模块路径映射（从分析中提取）
CVE_TARGETS = [
    # Q2: Timer vs Remove UAF
    CVETarget("CVE-2024-47747", "Q2", "drivers/net/ethernet/seeq", "ether3 timer vs remove UAF"),
    CVETarget("CVE-2023-6932", "Q2", "net/ipv4", "IGMP timer refcount race"),
    
    # Q3: Workqueue/Task vs Lifecycle UAF
    CVETarget("CVE-2025-21970", "Q3", "drivers/net/ethernet/mellanox/mlx5", "mlx5 bridge workqueue crash"),
    CVETarget("CVE-2024-43869", "Q3", "kernel/events", "perf pending task work leak"),
    CVETarget("CVE-2023-52872", "Q3", "drivers/tty/n_gsm.c", "gsm cleanup race"),
    
    # Q4: Missing RCU Read-side Protection
    CVETarget("CVE-2024-27019", "Q4", "net/netfilter/nf_tables_api.c", "nft_obj_type_get RCU race"),
    
    # Q5: Missing SRCU Protection
    CVETarget("CVE-2022-49003", "Q5", "drivers/nvme/host", "nvme ns_head SRCU protection"),
    
    # Q6: Lock Order Violation
    CVETarget("CVE-2023-53522", "Q6", "kernel/cgroup/freezer.c", "cpu_hotplug vs freezer_mutex"),
    CVETarget("CVE-2024-27021", "Q6", "drivers/net/ethernet/marvell/mvpp2", "RTNL LED deadlock"),
    CVETarget("CVE-2024-50245", "Q6", "fs/ntfs3", "lock subclass deadlock"),
    CVETarget("CVE-2025-21986", "Q6", "net/switchdev", "recursive notifier deadlock"),
    CVETarget("CVE-2025-22014", "Q6", "drivers/soc/qcom", "pdr workqueue mutex deadlock"),
    
    # Q7: Sleep in Atomic Context
    CVETarget("CVE-2021-47449", "Q7", "drivers/net/ethernet/intel/ice", "ice ptp spinlock mutex"),
    CVETarget("CVE-2024-50138", "Q7", "kernel/bpf/ringbuf.c", "bpf ringbuf raw spinlock"),
    
    # Q8: NMI Context Lock
    CVETarget("CVE-2024-48876", "Q8", "lib/stackdepot.c", "stackdepot NMI lock"),
    
    # Q9: Memory Visibility
    CVETarget("CVE-2022-49420", "Q9", "net/ipv6", "sk_bound_dev_if data race"),
    CVETarget("CVE-2022-49577", "Q9", "net/ipv4/udp.c", "sysctl_udp_l3mdev_accept race"),
    CVETarget("CVE-2022-49637", "Q9", "net/ipv4/fib_frontend.c", "sysctl_fib_sync_mem race"),
    CVETarget("CVE-2024-41005", "Q9", "net/core/dev.c", "napi poll_owner race"),
    
    # Q10: Lock Coverage Missing
    CVETarget("CVE-2021-47379", "Q10", "block/blk-cgroup.c", "blkcg lock coverage UAF"),
    CVETarget("CVE-2024-46858", "Q10", "net/mptcp", "mptcp pm lock outside access"),
    CVETarget("CVE-2024-46866", "Q10", "drivers/gpu/drm/xe", "xe bo lock missing"),
    CVETarget("CVE-2025-38643", "Q10", "net/wireless/reg.c", "cfg80211 wiphy mutex"),
    
    # Q11: Disconnect/Resume Race
    CVETarget("CVE-2023-53551", "Q11", "drivers/usb/gadget/function/u_serial.c", "gserial disconnect resume"),
    
    # Q12: Runtime PM Barrier
    CVETarget("CVE-2024-35809", "Q12", "drivers/pci", "pci runtime PM barrier"),
    
    # Q13: Waitqueue Entry Lifecycle
    CVETarget("CVE-2024-50082", "Q13", "block/blk-rq-qos.c", "rq_qos waitqueue crash"),
    
    # Q14: Deadlock Retry UAF
    CVETarget("CVE-2023-52486", "Q14", "drivers/gpu/drm/drm_plane.c", "drm page_flip retry UAF"),
]


def ensure_output_dir():
    """确保输出目录存在"""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    return OUTPUT_DIR


def get_spec_for_query(query_id: str) -> Optional[Path]:
    """获取 Query 对应的 spec 文件"""
    # 映射 Q1-Q14 到文件名
    query_map = {
        "Q1": "q1_cyclic_delayed_work_uaf.concord",
        "Q2": "q2_timer_remove_uaf.concord",
        "Q3": "q3_workqueue_lifecycle_uaf.concord",
        "Q4": "q4_missing_rcu_protection.concord",
        "Q5": "q5_missing_srcu_protection.concord",
        "Q6": "q6_lock_order_violation.concord",
        "Q7": "q7_sleep_in_atomic.concord",
        "Q8": "q8_nmi_context_lock.concord",
        "Q9": "q9_memory_visibility.concord",
        "Q10": "q10_lock_coverage_missing.concord",
        "Q11": "q11_disconnect_resume_race.concord",
        "Q12": "q12_runtime_pm_barrier.concord",
        "Q13": "q13_waitqueue_lifecycle.concord",
        "Q14": "q14_deadlock_retry_uaf.concord",
    }
    
    if query_id not in query_map:
        return None
    
    spec_file = SPECS_DIR / query_map[query_id]
    topology_file = SPECS_DIR / "linux_kernel_topology.concord"
    
    if spec_file.exists() and topology_file.exists():
        return spec_file
    return None


def get_target_path(target: CVETarget) -> Path:
    """获取检测目标的完整路径"""
    return LINUX_GIT / target.module_path


def run_concord(target: CVETarget, skip_c2graph: bool = False, dry_run: bool = False) -> dict:
    """
    运行 ConCord 分析
    
    返回:
        {
            "cve_id": str,
            "query_id": str,
            "status": "success" | "error" | "skipped",
            "findings": int,
            "time_s": float,
            "error": str | None,
            "output_file": str | None,
        }
    """
    result = {
        "cve_id": target.cve_id,
        "query_id": target.query_id,
        "description": target.description,
        "module_path": target.module_path,
        "status": "pending",
        "findings": 0,
        "time_s": 0.0,
        "error": None,
        "output_file": None,
    }
    
    target_path = get_target_path(target)
    spec_file = get_spec_for_query(target.query_id)
    topology_file = SPECS_DIR / "linux_kernel_topology.concord"
    
    # 检查路径
    if not target_path.exists():
        result["status"] = "skipped"
        result["error"] = f"Target path not found: {target_path}"
        return result
    
    if not spec_file:
        result["status"] = "skipped"
        result["error"] = f"Spec file not found for {target.query_id}"
        return result
    
    if dry_run:
        result["status"] = "dry_run"
        print(f"  [DRY-RUN] Would run: target={target_path}, spec={spec_file}")
        return result
    
    # 构建命令
    cmd = [
        sys.executable,
        str(PROJECT_ROOT / "concord" / "main.py"),
        "-t", str(target_path),
        "--spec", str(topology_file),
        "--spec", str(spec_file),
    ]
    
    if skip_c2graph:
        cmd.append("--skip-c2graph")
    
    # 设置环境变量禁用 LLM
    env = os.environ.copy()
    env["LLM_EVAL"] = "0"
    env["CONCORD_LLM_DISABLED"] = "1"
    
    # 运行
    print(f"  Running: {' '.join(cmd[:6])}...")
    t0 = time.perf_counter()
    
    try:
        proc = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=600,  # 10 分钟超时
            env=env,
            cwd=str(PROJECT_ROOT),
        )
        
        result["time_s"] = time.perf_counter() - t0
        
        # 解析输出
        if proc.returncode == 0:
            result["status"] = "success"
            # 尝试从输出解析 findings 数量
            for line in proc.stdout.split("\n"):
                if "Found" in line and "violations" in line:
                    try:
                        num = int(line.split("Found")[1].split("violations")[0].strip())
                        result["findings"] = num
                    except:
                        pass
        else:
            result["status"] = "error"
            result["error"] = proc.stderr[-1000:] if proc.stderr else "Unknown error"
        
        # 保存输出
        output_file = OUTPUT_DIR / f"{target.cve_id}_output.txt"
        with open(output_file, "w") as f:
            f.write(f"=== {target.cve_id} ({target.query_id}) ===\n")
            f.write(f"Target: {target_path}\n")
            f.write(f"Spec: {spec_file}\n")
            f.write(f"Return code: {proc.returncode}\n")
            f.write(f"Time: {result['time_s']:.2f}s\n")
            f.write("\n=== STDOUT ===\n")
            f.write(proc.stdout)
            f.write("\n=== STDERR ===\n")
            f.write(proc.stderr)
        
        result["output_file"] = str(output_file)
        
    except subprocess.TimeoutExpired:
        result["status"] = "timeout"
        result["error"] = "Timeout after 600s"
        result["time_s"] = 600.0
    except Exception as e:
        result["status"] = "error"
        result["error"] = str(e)
        result["time_s"] = time.perf_counter() - t0
    
    return result


def print_summary(results: list[dict]):
    """打印汇总结果"""
    print("\n" + "=" * 80)
    print("  检测结果汇总")
    print("=" * 80)
    
    total = len(results)
    success = sum(1 for r in results if r["status"] == "success")
    errors = sum(1 for r in results if r["status"] == "error")
    skipped = sum(1 for r in results if r["status"] == "skipped")
    timeout = sum(1 for r in results if r["status"] == "timeout")
    total_findings = sum(r["findings"] for r in results)
    total_time = sum(r["time_s"] for r in results)
    
    print(f"\n总计: {total} CVE")
    print(f"  成功: {success}")
    print(f"  错误: {errors}")
    print(f"  跳过: {skipped}")
    print(f"  超时: {timeout}")
    print(f"\n发现问题总数: {total_findings}")
    print(f"总耗时: {total_time:.1f}s ({total_time/60:.1f} min)")
    
    # 按 Query 分组统计
    print("\n按 Query 分组:")
    query_stats = {}
    for r in results:
        qid = r["query_id"]
        if qid not in query_stats:
            query_stats[qid] = {"total": 0, "success": 0, "findings": 0}
        query_stats[qid]["total"] += 1
        if r["status"] == "success":
            query_stats[qid]["success"] += 1
        query_stats[qid]["findings"] += r["findings"]
    
    for qid in sorted(query_stats.keys(), key=lambda x: int(x[1:])):
        stats = query_stats[qid]
        print(f"  {qid}: {stats['success']}/{stats['total']} 成功, {stats['findings']} 发现")
    
    # 有发现的 CVE
    with_findings = [r for r in results if r["findings"] > 0]
    if with_findings:
        print(f"\n有发现的 CVE ({len(with_findings)}):")
        for r in with_findings:
            print(f"  - {r['cve_id']} ({r['query_id']}): {r['findings']} 发现")


def main():
    parser = argparse.ArgumentParser(description="Linux Kernel 并发漏洞检测")
    parser.add_argument("--dry-run", action="store_true", help="只打印命令，不实际执行")
    parser.add_argument("--skip-c2graph", action="store_true", help="跳过 C2Graph，使用已有 CPG")
    parser.add_argument("--cve", type=str, help="只检测指定的 CVE (如 CVE-2024-47747)")
    parser.add_argument("--query", type=str, help="只检测指定的 Query (如 Q2)")
    parser.add_argument("--limit", type=int, help="限制检测数量")
    
    args = parser.parse_args()
    
    print("=" * 80)
    print("  Linux Kernel 并发漏洞检测")
    print("=" * 80)
    print(f"Specs 目录: {SPECS_DIR}")
    print(f"目标目录: {LINUX_GIT}")
    print(f"输出目录: {OUTPUT_DIR}")
    
    # 过滤目标
    targets = CVE_TARGETS
    
    if args.cve:
        targets = [t for t in targets if t.cve_id == args.cve]
        if not targets:
            print(f"Error: CVE {args.cve} not found")
            sys.exit(1)
    
    if args.query:
        targets = [t for t in targets if t.query_id == args.query]
        if not targets:
            print(f"Error: Query {args.query} not found")
            sys.exit(1)
    
    if args.limit:
        targets = targets[:args.limit]
    
    print(f"\n待检测 CVE: {len(targets)}")
    
    # 确保输出目录
    ensure_output_dir()
    
    # 串行检测
    results = []
    for i, target in enumerate(targets, 1):
        print(f"\n[{i}/{len(targets)}] {target.cve_id} ({target.query_id})")
        print(f"  模块: {target.module_path}")
        print(f"  描述: {target.description}")
        
        result = run_concord(target, skip_c2graph=args.skip_c2graph, dry_run=args.dry_run)
        results.append(result)
        
        # 打印即时结果
        status_icon = {
            "success": "✓",
            "error": "✗",
            "skipped": "○",
            "timeout": "⏱",
            "dry_run": "~",
        }.get(result["status"], "?")
        
        print(f"  {status_icon} {result['status']} ({result['time_s']:.1f}s)")
        if result["findings"] > 0:
            print(f"    发现: {result['findings']}")
        if result["error"]:
            print(f"    错误: {result['error'][:100]}")
    
    # 打印汇总
    if not args.dry_run:
        print_summary(results)
        
        # 保存结果
        results_file = OUTPUT_DIR / "detection_results.json"
        with open(results_file, "w") as f:
            json.dump(results, f, indent=2, ensure_ascii=False)
        print(f"\n结果已保存到: {results_file}")


if __name__ == "__main__":
    main()
