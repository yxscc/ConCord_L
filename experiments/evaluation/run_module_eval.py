#!/usr/bin/env python3
"""
基于模块的 ConCord 评估脚本

对指定模块的特定版本运行 ConCord 检测，然后评估召回率。
"""

import os
import sys
import json
import time
import subprocess
from pathlib import Path
from datetime import datetime

PROJECT_ROOT = Path("/home/ConCord")
LINUX_GIT = PROJECT_ROOT / "targets" / "linux.git"
EVALUATION_DIR = PROJECT_ROOT / "experiments" / "evaluation"
MODULE_CONFIG_FILE = EVALUATION_DIR / "module_eval_config.json"
RESULTS_DIR = EVALUATION_DIR / "results"

# Specs 配置
SPECS_DIR = PROJECT_ROOT / "experiments" / "recall" / "linux_kernel" / "specs"
TOPOLOGY = SPECS_DIR / "linux_kernel_topology.concord"

SPECS = [
    SPECS_DIR / "q1_cyclic_delayed_work_uaf.concord",
    SPECS_DIR / "q2_timer_remove_uaf.concord",
    SPECS_DIR / "q3_workqueue_lifecycle_uaf.concord",
    SPECS_DIR / "q4_missing_rcu_protection.concord",
    SPECS_DIR / "q5_missing_srcu_protection.concord",
    SPECS_DIR / "q6_lock_order_violation.concord",
    SPECS_DIR / "q7_sleep_in_atomic.concord",
    SPECS_DIR / "q8_nmi_context_lock.concord",
    SPECS_DIR / "q15_sleep_in_rcu.concord",
    SPECS_DIR / "q11_disconnect_resume_race.concord",
    SPECS_DIR / "q12_runtime_pm_barrier.concord",
    SPECS_DIR / "q13_waitqueue_lifecycle.concord",
    SPECS_DIR / "q14_deadlock_retry_uaf.concord",
    SPECS_DIR / "q16_publish_before_init.concord",
    SPECS_DIR / "q17_async_free_uaf.concord",
    SPECS_DIR / "q18_bh_lock_context_deadlock.concord",
    SPECS_DIR / "q19_netdev_unregister_lookup_uaf.concord",
    SPECS_DIR / "q20_netdev_state_uaf.concord",
    SPECS_DIR / "q21_object_lifecycle_uaf.concord",
    SPECS_DIR / "q22_nonatomic_stats_race.concord",
    SPECS_DIR / "q23_device_refcount_missing.concord",
]


def load_module_config():
    """加载模块评估配置"""
    with open(MODULE_CONFIG_FILE, 'r') as f:
        return json.load(f)


def checkout_version(version):
    """切换到指定版本"""
    print(f"  Checking out version: {version}")
    
    # 先 stash 任何本地修改
    subprocess.run(['git', 'stash'], cwd=LINUX_GIT, capture_output=True)
    
    # checkout 到指定版本
    result = subprocess.run(
        ['git', 'checkout', version],
        cwd=LINUX_GIT,
        capture_output=True,
        text=True
    )
    
    if result.returncode != 0:
        print(f"  Warning: checkout failed: {result.stderr[:200]}")
        return False
    
    # 验证当前版本
    result = subprocess.run(
        ['git', 'rev-parse', 'HEAD'],
        cwd=LINUX_GIT,
        capture_output=True,
        text=True
    )
    current = result.stdout.strip()[:12]
    print(f"  Current HEAD: {current}")
    
    return True


def count_module_loc(module_path, root_files_only=False):
    """统计模块代码量 (LOC)"""
    target_path = LINUX_GIT / module_path
    if not target_path.exists():
        return {"error": "path not found"}
    
    stats = {
        "c_files": 0,
        "h_files": 0,
        "c_lines": 0,
        "h_lines": 0,
        "total_files": 0,
        "total_lines": 0,
    }
    
    for ext, key_files, key_lines in [(".c", "c_files", "c_lines"), (".h", "h_files", "h_lines")]:
        if root_files_only:
            # 只统计根目录文件
            file_iter = target_path.glob(f"*{ext}")
        else:
            file_iter = target_path.rglob(f"*{ext}")
        for fpath in file_iter:
            if fpath.is_file():
                stats[key_files] += 1
                try:
                    with open(fpath, 'r', errors='ignore') as f:
                        stats[key_lines] += sum(1 for _ in f)
                except Exception:
                    pass
    
    stats["total_files"] = stats["c_files"] + stats["h_files"]
    stats["total_lines"] = stats["c_lines"] + stats["h_lines"]
    return stats


def prepare_root_only_target(module_path, temp_base_dir):
    """为 root_files_only 模式准备临时目录，只包含根目录文件"""
    import shutil
    
    source_path = LINUX_GIT / module_path
    temp_target = Path(temp_base_dir) / module_path.replace('/', '_')
    
    # 清理旧目录
    if temp_target.exists():
        shutil.rmtree(temp_target)
    temp_target.mkdir(parents=True, exist_ok=True)
    
    # 复制根目录的 .c 和 .h 文件
    copied = 0
    for ext in ['*.c', '*.h']:
        for fpath in source_path.glob(ext):
            if fpath.is_file():
                shutil.copy2(fpath, temp_target / fpath.name)
                copied += 1
    
    print(f"  Prepared root-only target: {copied} files copied to {temp_target}")
    return temp_target


def run_detection(module_path, output_dir, timeout=None, root_files_only=False, target_path_override=None):
    """运行 ConCord 检测
    
    Args:
        module_path: 模块路径 (相对于 LINUX_GIT)
        output_dir: 输出目录
        timeout: 超时时间
        root_files_only: 是否只分析根目录文件
        target_path_override: 覆盖的目标路径 (用于 root_files_only 模式)
    """
    if target_path_override:
        target_path = Path(target_path_override)
    else:
        target_path = LINUX_GIT / module_path
    
    if not target_path.exists():
        return {
            "status": "error",
            "error": f"Path not found: {target_path}",
        }
    
    # 统计代码量
    loc_stats = count_module_loc(module_path, root_files_only=root_files_only)
    print(f"  Module LOC: {loc_stats.get('total_lines', 0):,} lines in {loc_stats.get('total_files', 0)} files")
    print(f"    - C files: {loc_stats.get('c_files', 0)} ({loc_stats.get('c_lines', 0):,} lines)")
    print(f"    - H files: {loc_stats.get('h_files', 0)} ({loc_stats.get('h_lines', 0):,} lines)")
    if root_files_only:
        print(f"    - Mode: root files only (no subdirectories)")
    
    # 构建命令
    cmd = [
        sys.executable,
        str(PROJECT_ROOT / "concord" / "main.py"),
        "-t", str(target_path),
        "--spec", str(TOPOLOGY),
    ]
    for spec in SPECS:
        if spec.exists():
            cmd += ["--spec", str(spec)]
    
    # 环境变量
    env = os.environ.copy()
    env["LLM_EVAL"] = "0"
    env["PYTHONUNBUFFERED"] = "1"
    env["CONCORD_OUTPUT_DIR"] = str(output_dir)
    
    output_dir.mkdir(parents=True, exist_ok=True)
    
    print(f"  Running ConCord on {module_path}...")
    print(f"  Output dir: {output_dir}")
    print(f"  Start time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    t0 = time.perf_counter()
    
    try:
        output_file = output_dir / "output.txt"
        with open(output_file, "w", buffering=1) as f:
            f.write(f"Module: {module_path}\n")
            f.write(f"{'='*80}\n")
            f.flush()
            
            proc = subprocess.Popen(
                cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                bufsize=1,
                env=env,
                cwd=str(PROJECT_ROOT),
            )
            
            stdout_lines = []
            for line in proc.stdout:
                print(f"    {line}", end='', flush=True)
                f.write(line)
                f.flush()
                stdout_lines.append(line)
            
            proc.wait()
            elapsed = time.perf_counter() - t0
            
            f.write(f"\n{'='*80}\n")
            f.write(f"Return code: {proc.returncode}\n")
            f.write(f"Time: {elapsed:.2f}s\n")
        
        end_time = datetime.now()
        print(f"  End time: {end_time.strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"  Elapsed: {elapsed:.1f}s ({elapsed/60:.1f}min)")
        
        result = {
            "status": "success" if proc.returncode == 0 else "error",
            "time_s": elapsed,
            "time_min": round(elapsed / 60, 2),
            "returncode": proc.returncode,
            "loc_stats": loc_stats,
            "lines_per_second": round(loc_stats.get("total_lines", 0) / elapsed, 1) if elapsed > 0 else 0,
        }
        
        # 读取报告 (ConCord 输出的 report.json 已经是聚合后的)
        report_file = output_dir / "report.json"
        if report_file.exists():
            with open(report_file) as rf:
                report = json.load(rf)
                if isinstance(report, dict):
                    result["total_findings"] = report.get("total", 0)
                    result["raw_findings"] = report.get("raw_findings", result["total_findings"])
                    result["findings"] = report.get("bugs", [])
                elif isinstance(report, list):
                    result["total_findings"] = len(report)
                    result["raw_findings"] = len(report)
                    result["findings"] = report
                
                # 聚合信息直接从报告获取
                result["aggregated_findings_summary"] = {
                    "total": result["total_findings"],
                    "raw_findings": result.get("raw_findings", result["total_findings"]),
                    "duplicates_removed": result.get("raw_findings", 0) - result["total_findings"],
                }
        
        return result
        
    except subprocess.TimeoutExpired:
        return {
            "status": "timeout",
            "error": f"Timeout after {timeout}s",
            "time_s": timeout,
        }
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "time_s": time.perf_counter() - t0,
        }


def run_single_module(module_name, version, expected_bugs, output_dir, 
                      root_files_only=False, target_path=None):
    """运行单个模块的评估
    
    Args:
        module_name: 模块名称
        version: Git commit 版本
        expected_bugs: 预期 bug 列表
        output_dir: 输出目录
        root_files_only: 是否只分析根目录文件
        target_path: 实际分析的目标路径 (用于 root_files_only)
    """
    print(f"\n{'='*60}")
    print(f"Module: {module_name}")
    print(f"Version: {version}")
    print(f"Expected bugs: {len(expected_bugs)}")
    if root_files_only:
        print(f"Mode: root files only")
    print(f"{'='*60}")
    
    # 切换版本
    if not checkout_version(version):
        return {"status": "error", "error": "checkout failed"}
    
    # 准备目标路径
    actual_target = None
    if root_files_only and target_path:
        # 为 root_files_only 模式准备临时目录
        actual_target = prepare_root_only_target(target_path, output_dir.parent / "temp_targets")
    
    # 运行检测
    detection_result = run_detection(
        target_path or module_name, 
        output_dir,
        root_files_only=root_files_only,
        target_path_override=actual_target
    )
    
    print(f"\n  Detection completed:")
    print(f"    Status: {detection_result.get('status')}")
    print(f"    Time: {detection_result.get('time_s', 0):.1f}s ({detection_result.get('time_min', 0):.1f}min)")
    total = detection_result.get('total_findings', 0)
    raw = detection_result.get('raw_findings', total)
    if raw != total:
        print(f"    Findings: {total} (raw: {raw}, dedup: {raw - total})")
    else:
        print(f"    Findings: {total}")
    loc = detection_result.get('loc_stats', {})
    if loc:
        print(f"    LOC: {loc.get('total_lines', 0):,} lines")
        print(f"    Speed: {detection_result.get('lines_per_second', 0):.1f} lines/sec")
    
    return {
        "module": module_name,
        "version": version,
        "detection": detection_result,
        "expected_bugs": len(expected_bugs),
    }


def main():
    import argparse
    parser = argparse.ArgumentParser(description='Module-based ConCord Evaluation')
    parser.add_argument('--module', type=str, action='append', help='Module to test (can be specified multiple times, e.g., --module net/core --module drivers/net)')
    parser.add_argument('--timeout', type=int, default=None, help='Timeout per module (seconds, None=no limit)')
    parser.add_argument('--list', action='store_true', help='List available modules')
    parser.add_argument('--all', action='store_true', help='Test all configured modules')
    args = parser.parse_args()
    
    # 加载配置
    config = load_module_config()
    
    if args.list:
        print("Available modules:")
        for entry in config:
            version_date = entry.get('version_date', 'N/A')
            print(f"  {entry['module']}: {entry['expected_bugs']} bugs, version {entry['version']} ({version_date})")
        return
    
    # 创建输出目录
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    run_dir = RESULTS_DIR / f"module_eval_{timestamp}"
    run_dir.mkdir(parents=True, exist_ok=True)
    
    # 选择要测试的模块
    if args.all:
        modules_to_test = config
    elif args.module:
        modules_to_test = []
        for mod in args.module:
            matched = [e for e in config if e['module'] == mod]
            if not matched:
                print(f"Module not found: {mod}")
                print("Use --list to see available modules")
                return
            modules_to_test.extend(matched)
    else:
        # 默认只测试第一个模块
        modules_to_test = config[:1]
    
    print(f"ConCord Module-Based Evaluation")
    print(f"Output: {run_dir}")
    print(f"Modules to test: {len(modules_to_test)}")
    
    results = []
    
    for entry in modules_to_test:
        module_name = entry['module']
        version = entry['version']
        expected_bugs = entry['bug_ids']
        root_files_only = entry.get('root_files_only', False)
        target_path = entry.get('target_path', module_name)
        
        module_output_dir = run_dir / module_name.replace('/', '_')
        
        result = run_single_module(
            module_name, 
            version, 
            expected_bugs, 
            module_output_dir,
            root_files_only=root_files_only,
            target_path=target_path
        )
        results.append(result)
    
    # 保存汇总
    summary = {
        "timestamp": timestamp,
        "total_modules": len(modules_to_test),
        "results": results,
    }
    
    with open(run_dir / "summary.json", "w") as f:
        json.dump(summary, f, indent=2, ensure_ascii=False)
    
    # 切换回 master
    print("\n\nRestoring to master branch...")
    subprocess.run(['git', 'checkout', 'master'], cwd=LINUX_GIT, capture_output=True)
    
    print(f"\n{'='*60}")
    print("EVALUATION COMPLETE")
    print(f"{'='*60}")
    print(f"Results saved to: {run_dir}")


if __name__ == "__main__":
    main()
