#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Linux Kernel 并发漏洞检测脚本 (v2 - 支持版本切换)

功能：
1. 针对 Linux 内核并发漏洞进行模块级检测
2. 自动切换到包含漏洞的代码版本 (fix_commit^)
3. 使用 ConCord v4 DSL 进行分析
4. 串行执行（每个 CVE 切换版本后检测）

用法：
    python3 run_detection_v2.py [--dry-run] [--skip-c2graph] [--cve CVE-ID] [--no-checkout]
"""

import os
import sys
import json
import time
import argparse
import subprocess
import shutil
from pathlib import Path
from dataclasses import dataclass
from typing import Optional, Dict

# 项目根目录
PROJECT_ROOT = Path("/home/ConCord")
LINUX_GIT = PROJECT_ROOT / "targets" / "linux.git"
SPECS_DIR = PROJECT_ROOT / "experiments" / "recall" / "linux_kernel" / "specs"
VULNS_DIR = PROJECT_ROOT / "experiments" / "recall" / "linux_kernel" / "vulns"
OUTPUT_DIR = PROJECT_ROOT / "experiments" / "recall" / "linux_kernel" / "detection_results_v2"


@dataclass
class CVETarget:
    """CVE 检测目标"""
    cve_id: str
    query_id: str
    module_path: str
    description: str
    fix_commit: Optional[str] = None
    files: Optional[list] = None


def load_cve_metadata() -> Dict[str, dict]:
    """从多个目录加载 CVE 元数据"""
    metadata = {}
    
    # 1. 从 vulns 目录加载（旧格式）
    if VULNS_DIR.exists():
        for vuln_dir in VULNS_DIR.iterdir():
            if not vuln_dir.is_dir():
                continue
            meta_file = vuln_dir / "metadata.json"
            if meta_file.exists():
                try:
                    with open(meta_file) as f:
                        data = json.load(f)
                        cve = data.get("cve")
                        if cve:
                            metadata[cve] = data
                except Exception as e:
                    print(f"Warning: Failed to load {meta_file}: {e}")
    
    # 2. 从 concurrency_cve_reports/linux_kernel 加载（NVD 格式）
    cve_reports_dir = PROJECT_ROOT / "concurrency_cve_reports" / "linux_kernel"
    if cve_reports_dir.exists():
        import re
        for cve_dir in cve_reports_dir.iterdir():
            if not cve_dir.is_dir():
                continue
            cve_id = cve_dir.name
            if cve_id in metadata:
                continue  # 已有数据，跳过
            
            meta_file = cve_dir / "metadata.json"
            if meta_file.exists():
                try:
                    with open(meta_file) as f:
                        data = json.load(f)
                    
                    # NVD 格式：从 references 提取 fix_commit
                    fix_commit = None
                    cve_data = data.get("cve", {})
                    refs = cve_data.get("references", [])
                    
                    for ref in refs:
                        url = ref.get("url", "")
                        # 匹配 git.kernel.org/stable/c/HASH 或 github.com/.../commit/HASH
                        m = re.search(r"git\.kernel\.org/stable/c/([a-f0-9]{40})", url)
                        if m:
                            fix_commit = m.group(1)
                            break
                        m = re.search(r"github\.com/.+/commit/([a-f0-9]{40})", url)
                        if m:
                            fix_commit = m.group(1)
                            break
                    
                    if fix_commit:
                        metadata[cve_id] = {
                            "cve": cve_id,
                            "fix_commit": fix_commit,
                            "source": "concurrency_cve_reports",
                        }
                except Exception as e:
                    pass  # 静默忽略解析错误
    
    return metadata


# CVE -> 模块路径映射
CVE_TARGETS = [
    # Q1: Cyclic Delayed Work Teardown UAF
    CVETarget("CVE-2025-40003", "Q1", "drivers/net/ethernet/mscc", "ocelot delayed work UAF"),
    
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


def git_checkout(commit: str, cwd: Path) -> bool:
    """切换到指定 commit"""
    try:
        # 先 reset 任何未提交的更改
        subprocess.run(
            ["git", "checkout", "."],
            cwd=str(cwd),
            capture_output=True,
            timeout=30,
        )
        
        # 切换版本
        result = subprocess.run(
            ["git", "checkout", commit],
            cwd=str(cwd),
            capture_output=True,
            text=True,
            timeout=60,
        )
        
        if result.returncode != 0:
            print(f"    Git checkout 失败: {result.stderr[:200]}")
            return False
        
        return True
    except Exception as e:
        print(f"    Git checkout 异常: {e}")
        return False


def git_get_current_commit(cwd: Path) -> str:
    """获取当前 commit"""
    try:
        result = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            cwd=str(cwd),
            capture_output=True,
            text=True,
            timeout=10,
        )
        return result.stdout.strip()[:12]
    except:
        return "unknown"


def run_concord(target: CVETarget, skip_c2graph: bool = False, dry_run: bool = False, 
                do_checkout: bool = True, cve_metadata: Dict[str, dict] = None) -> dict:
    """
    运行 ConCord 分析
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
        "commit_used": None,
        "fix_commit": None,
    }
    
    target_path = LINUX_GIT / target.module_path
    spec_file = get_spec_for_query(target.query_id)
    topology_file = SPECS_DIR / "linux_kernel_topology.concord"
    
    # 获取 fix_commit
    fix_commit = None
    if cve_metadata and target.cve_id in cve_metadata:
        fix_commit = cve_metadata[target.cve_id].get("fix_commit")
        result["fix_commit"] = fix_commit
    
    # 检查路径
    if not target_path.exists():
        result["status"] = "skipped"
        result["error"] = f"Target path not found: {target_path}"
        return result
    
    if not spec_file:
        result["status"] = "skipped"
        result["error"] = f"Spec file not found for {target.query_id}"
        return result
    
    # 版本切换
    if do_checkout and fix_commit:
        vulnerable_commit = f"{fix_commit}^"  # 修复前一个 commit
        print(f"  ⏳ 切换到漏洞版本: {vulnerable_commit}")
        if not git_checkout(vulnerable_commit, LINUX_GIT):
            result["status"] = "error"
            result["error"] = f"Failed to checkout {vulnerable_commit}"
            return result
        result["commit_used"] = git_get_current_commit(LINUX_GIT)
        print(f"    ✓ 当前版本: {result['commit_used']}")
    else:
        result["commit_used"] = git_get_current_commit(LINUX_GIT)
        if do_checkout and not fix_commit:
            print(f"  ⚠ 无 fix_commit 信息，使用当前版本: {result['commit_used']}")
    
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
    env["PYTHONUNBUFFERED"] = "1"
    
    # 为每个 CVE 创建独立的输出目录
    cve_output_dir = OUTPUT_DIR / target.cve_id
    cve_output_dir.mkdir(parents=True, exist_ok=True)
    
    # 设置 concord_output 到 CVE 专属目录
    env["CONCORD_OUTPUT_DIR"] = str(cve_output_dir)
    
    # 运行
    print(f"  🔍 运行检测...")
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
        paths_found = 0
        violations_found = 0
        
        for line in proc.stdout.split("\n"):
            # 统计 [Path] 输出行
            if line.strip().startswith("[Path]"):
                paths_found += 1
            # 解析 violations 数量
            if "Found" in line and "violations" in line:
                try:
                    num = int(line.split("Found")[1].split("violations")[0].strip())
                    violations_found = num
                except:
                    pass
        
        result["findings"] = violations_found
        result["paths_found"] = paths_found
        
        if proc.returncode == 0:
            result["status"] = "success"
        else:
            result["status"] = "error"
            result["error"] = proc.stderr[-500:] if proc.stderr else "Unknown error"
        
        # 保存完整输出（包含详细日志）
        output_file = cve_output_dir / "detection_output.txt"
        with open(output_file, "w") as f:
            f.write(f"{'=' * 80}\n")
            f.write(f"CVE: {target.cve_id} ({target.query_id})\n")
            f.write(f"{'=' * 80}\n")
            f.write(f"Target: {target_path}\n")
            f.write(f"Spec: {spec_file}\n")
            f.write(f"Commit: {result['commit_used']}\n")
            f.write(f"Fix commit: {fix_commit}\n")
            f.write(f"Return code: {proc.returncode}\n")
            f.write(f"Time: {result['time_s']:.2f}s\n")
            f.write(f"Paths found: {paths_found}\n")
            f.write(f"Violations: {violations_found}\n")
            f.write(f"\n{'=' * 80}\n")
            f.write("STDOUT\n")
            f.write(f"{'=' * 80}\n")
            f.write(proc.stdout)
            f.write(f"\n{'=' * 80}\n")
            f.write("STDERR\n")
            f.write(f"{'=' * 80}\n")
            f.write(proc.stderr)
        
        result["output_file"] = str(output_file)
        result["output_dir"] = str(cve_output_dir)
        
        # 读取 report.json（现在直接写入 cve_output_dir）
        cve_report = cve_output_dir / "report.json"
        if cve_report.exists():
            try:
                with open(cve_report) as rf:
                    report_data = json.load(rf)
                    result["report_total"] = report_data.get("total", 0)
                    result["bugs"] = report_data.get("bugs", [])
            except:
                pass
        
    except subprocess.TimeoutExpired:
        result["status"] = "timeout"
        result["error"] = "Timeout after 600s"
        result["time_s"] = 600.0
    except Exception as e:
        result["status"] = "error"
        result["error"] = str(e)
        result["time_s"] = time.perf_counter() - t0
    
    return result


def print_summary(results: list):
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
            print(f"  - {r['cve_id']} ({r['query_id']}): {r['findings']} 发现 @ {r['commit_used']}")


def main():
    parser = argparse.ArgumentParser(description="Linux Kernel 并发漏洞检测 (v2 - 支持版本切换)")
    parser.add_argument("--dry-run", action="store_true", help="只打印命令，不实际执行")
    parser.add_argument("--skip-c2graph", action="store_true", help="跳过 C2Graph，使用已有 CPG")
    parser.add_argument("--cve", type=str, help="只检测指定的 CVE (如 CVE-2024-47747)")
    parser.add_argument("--query", type=str, help="只检测指定的 Query (如 Q2)")
    parser.add_argument("--limit", type=int, help="限制检测数量")
    parser.add_argument("--no-checkout", action="store_true", help="不切换版本，使用当前 HEAD")
    
    args = parser.parse_args()
    
    print("=" * 80)
    print("  Linux Kernel 并发漏洞检测 (v2 - 支持版本切换)")
    print("=" * 80)
    print(f"Specs 目录: {SPECS_DIR}")
    print(f"目标目录: {LINUX_GIT}")
    print(f"输出目录: {OUTPUT_DIR}")
    print(f"版本切换: {'禁用' if args.no_checkout else '启用'}")
    
    # 加载 CVE 元数据
    print("\n加载 CVE 元数据...")
    cve_metadata = load_cve_metadata()
    print(f"  已加载 {len(cve_metadata)} 个 CVE 元数据")
    
    # 保存原始 commit
    original_commit = git_get_current_commit(LINUX_GIT)
    print(f"  当前版本: {original_commit}")
    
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
    try:
        for i, target in enumerate(targets, 1):
            print(f"\n[{i}/{len(targets)}] {target.cve_id} ({target.query_id})")
            print(f"  模块: {target.module_path}")
            print(f"  描述: {target.description}")
            
            result = run_concord(
                target, 
                skip_c2graph=args.skip_c2graph, 
                dry_run=args.dry_run,
                do_checkout=not args.no_checkout,
                cve_metadata=cve_metadata,
            )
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
            
            # 显示详细结果
            paths = result.get("paths_found", 0)
            findings = result.get("findings", 0)
            report_total = result.get("report_total", 0)
            
            if paths > 0 or findings > 0 or report_total > 0:
                print(f"    📊 Paths: {paths}, Violations: {findings}, Report bugs: {report_total}")
            
            if result.get("output_dir"):
                print(f"    📁 输出目录: {result['output_dir']}")
            
            if result.get("error"):
                print(f"    ❌ 错误: {result['error'][:100]}")
    
    finally:
        # 恢复原始版本
        if not args.no_checkout and not args.dry_run:
            print(f"\n恢复原始版本: {original_commit}")
            git_checkout(original_commit, LINUX_GIT)
    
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
