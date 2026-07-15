#!/usr/bin/env python3
"""
多目标 ConCord 评估脚本

支持同时评估多个 target 模块，每个模块可以有不同的 git commit 版本。
设计为可扩展，便于添加新的 target。

Gremlin 连接由 concord/main.py 读取仓库内 C2Graph/config.json（host/port），
也可用环境变量 CONCORD_GREMLIN_HOST / CONCORD_GREMLIN_PORT 覆盖。

用法:
    # 评估指定模块
    python run_multi_target_eval.py --targets net/core drivers/net_root

    # 评估所有已配置的模块
    python run_multi_target_eval.py --all

    # 列出可用模块
    python run_multi_target_eval.py --list

    # 使用论文 8-module eligible 配置
    python run_multi_target_eval.py \
        --config experiments/evaluation/configs/paper_8module_eligible_config.json \
        --all \
        --output eval_paper_8module_eligible_YYYYMMDD

    # 只评估特定类型的模块
    python run_multi_target_eval.py --category network
"""

import os
import sys
import json
import time
import subprocess
import shutil
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Optional, Any
from dataclasses import dataclass, asdict, field

PROJECT_ROOT = Path(os.environ.get("CONCORD_PROJECT_ROOT", "/home/ConCord")).resolve()
LINUX_GIT = Path(os.environ.get("CONCORD_LINUX_GIT", str(PROJECT_ROOT / "targets" / "linux.git"))).resolve()
EVALUATION_DIR = Path(
    os.environ.get("CONCORD_EVALUATION_DIR", str(PROJECT_ROOT / "experiments" / "evaluation"))
).resolve()
MODULE_CONFIG_FILE = EVALUATION_DIR / "module_eval_config.json"
RESULTS_DIR = EVALUATION_DIR / "results"

# Specs 配置
SPECS_DIR = Path(
    os.environ.get(
        "CONCORD_SPECS_DIR",
        str(PROJECT_ROOT / "experiments" / "recall" / "linux_kernel" / "specs"),
    )
).resolve()
if not SPECS_DIR.exists():
    repo_specs = PROJECT_ROOT / "specs" / "linux_kernel"
    if repo_specs.exists():
        SPECS_DIR = repo_specs
TOPOLOGY = SPECS_DIR / "linux_kernel_topology.concord"

SPECS = sorted(
    p for p in SPECS_DIR.glob("*.concord")
    if p.name != TOPOLOGY.name and p.name != "linux_kernel_topology.concord"
)
DEFAULT_EXCLUDED_PATTERNS = ["DataRaceReadWrite"]


@dataclass
class TargetConfig:
    """目标模块配置"""
    module: str                     # 模块名称/ID
    target_path: str                # 实际分析路径 (相对于 linux.git)
    version: str                    # Git commit hash
    version_date: str               # commit 日期
    bug_ids: List[str]              # 预期 bug ID 列表
    root_files_only: bool = False   # 是否只分析根目录
    category: str = "other"         # 模块分类 (network, fs, kernel, drivers)
    description: str = ""           # 模块描述


@dataclass
class TargetResult:
    """单个目标的评估结果"""
    module: str
    version: str
    status: str                     # success, error, timeout
    time_s: float = 0.0
    total_findings: int = 0
    aggregated_findings: int = 0
    expected_bugs: int = 0
    recalled_bugs: int = 0          # 召回的 bug 数量 (由人工验证后填充)
    recall_rate: float = 0.0
    loc_stats: Dict = field(default_factory=dict)
    error: str = ""
    findings_by_pattern: Dict[str, int] = field(default_factory=dict)


@dataclass
class EvaluationSummary:
    """评估汇总"""
    timestamp: str
    total_targets: int
    total_bugs: int
    total_recalled: int
    overall_recall: float
    total_findings: int
    total_time_s: float
    results: List[TargetResult] = field(default_factory=list)


def load_target_configs(config_file: Path = MODULE_CONFIG_FILE) -> List[TargetConfig]:
    """从配置文件加载目标配置"""
    with open(config_file, 'r') as f:
        raw_config = json.load(f)
    
    targets = []
    for entry in raw_config:
        # 跳过没有 bug_ids 或 bug_ids 为空的条目
        if not entry.get('bug_ids'):
            continue
        
        # 推断 category
        module = entry['module']
        if module.startswith('net/') or module.startswith('drivers/net'):
            category = "network"
        elif module.startswith('fs/'):
            category = "filesystem"
        elif module.startswith('kernel/'):
            category = "kernel"
        elif module.startswith('drivers/'):
            category = "drivers"
        elif module.startswith('arch/'):
            category = "arch"
        else:
            category = "other"
        
        targets.append(TargetConfig(
            module=entry['module'],
            target_path=entry.get('target_path', entry['module']),
            version=entry['version'],
            version_date=entry.get('version_date', ''),
            bug_ids=entry['bug_ids'],
            root_files_only=entry.get('root_files_only', False),
            category=category,
            description=entry.get('note', ''),
        ))
    
    return targets


def checkout_version(version: str) -> bool:
    """切换到指定 git commit"""
    print(f"  Checking out: {version}")
    
    subprocess.run(['git', 'stash'], cwd=LINUX_GIT, capture_output=True)
    
    result = subprocess.run(
        ['git', 'checkout', '-f', version],
        cwd=LINUX_GIT,
        capture_output=True,
        text=True
    )
    
    if result.returncode != 0:
        print(f"  Warning: checkout failed: {result.stderr[:200]}")
        return False
    
    result = subprocess.run(
        ['git', 'rev-parse', 'HEAD'],
        cwd=LINUX_GIT,
        capture_output=True,
        text=True
    )
    print(f"  HEAD: {result.stdout.strip()[:12]}")
    return True


def count_loc(path: Path, root_files_only: bool = False) -> Dict:
    """统计代码行数"""
    if not path.exists():
        return {"error": "path not found", "total_lines": 0, "total_files": 0}
    
    stats = {"c_files": 0, "h_files": 0, "c_lines": 0, "h_lines": 0}
    
    for ext, key_f, key_l in [(".c", "c_files", "c_lines"), (".h", "h_files", "h_lines")]:
        glob_fn = path.glob if root_files_only else path.rglob
        for fpath in glob_fn(f"*{ext}"):
            if fpath.is_file():
                stats[key_f] += 1
                try:
                    with open(fpath, 'r', errors='ignore') as f:
                        stats[key_l] += sum(1 for _ in f)
                except Exception:
                    pass
    
    stats["total_files"] = stats["c_files"] + stats["h_files"]
    stats["total_lines"] = stats["c_lines"] + stats["h_lines"]
    return stats


def prepare_root_only_target(source_path: Path, temp_dir: Path) -> Path:
    """为 root_files_only 模式准备临时目录"""
    if temp_dir.exists():
        shutil.rmtree(temp_dir)
    temp_dir.mkdir(parents=True, exist_ok=True)
    
    copied = 0
    for ext in ['*.c', '*.h']:
        for fpath in source_path.glob(ext):
            if fpath.is_file():
                shutil.copy2(fpath, temp_dir / fpath.name)
                copied += 1
    
    print(f"  Prepared {copied} root files -> {temp_dir}")
    return temp_dir


def run_detection(
    target: TargetConfig,
    output_dir: Path,
    skip_c2graph: bool = False,
    exclude_patterns: Optional[List[str]] = None,
) -> TargetResult:
    """运行 ConCord 检测"""
    result = TargetResult(
        module=target.module,
        version=target.version,
        status="pending",
        expected_bugs=len(target.bug_ids),
    )
    
    # 确定目标路径
    source_path = LINUX_GIT / target.target_path
    if not source_path.exists():
        result.status = "error"
        result.error = f"Path not found: {source_path}"
        return result
    
    # root_files_only 模式需要准备临时目录
    if target.root_files_only:
        actual_target = prepare_root_only_target(
            source_path, 
            output_dir.parent / "temp_targets" / target.module.replace('/', '_')
        )
    else:
        actual_target = source_path
    
    # 统计 LOC
    result.loc_stats = count_loc(source_path, target.root_files_only)
    print(f"  LOC: {result.loc_stats.get('total_lines', 0):,} lines in {result.loc_stats.get('total_files', 0)} files")
    
    # 构建命令
    cmd = [
        sys.executable,
        str(PROJECT_ROOT / "concord" / "main.py"),
        "-t", str(actual_target),
        "--spec", str(TOPOLOGY),
    ]
    if skip_c2graph:
        cmd.append("--skip-c2graph")
    for spec in SPECS:
        if spec.exists():
            cmd += ["--spec", str(spec)]
    for pattern in exclude_patterns or []:
        cmd += ["--exclude-pattern", pattern]
    
    env = os.environ.copy()
    env["PYTHONUNBUFFERED"] = "1"
    env["CONCORD_OUTPUT_DIR"] = str(output_dir)
    
    output_dir.mkdir(parents=True, exist_ok=True)
    
    print(f"  Running ConCord...")
    t0 = time.perf_counter()
    raw_findings = 0
    
    try:
        output_file = output_dir / "output.txt"
        with open(output_file, "w", buffering=1) as f:
            f.write(f"Module: {target.module}\nVersion: {target.version}\n{'='*80}\n")
            
            proc = subprocess.Popen(
                cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                bufsize=1,
                env=env,
                cwd=str(PROJECT_ROOT),
            )
            
            for line in proc.stdout:
                print(f"    {line}", end='', flush=True)
                f.write(line)
            
            proc.wait()
        
        result.time_s = time.perf_counter() - t0
        result.status = "success" if proc.returncode == 0 else "error"
        
        # 解析报告 (ConCord 输出的 report.json 已经是聚合后的)
        report_file = output_dir / "report.json"
        if report_file.exists():
            with open(report_file) as rf:
                report = json.load(rf)
                if isinstance(report, dict):
                    result.total_findings = report.get("total", 0)
                    result.aggregated_findings = result.total_findings
                    raw_findings = report.get("raw_findings", result.total_findings)
                    bugs = report.get("bugs", [])
                    # 统计各 pattern 的 findings
                    for finding in bugs:
                        pattern = finding.get('pattern', 'unknown')
                        result.findings_by_pattern[pattern] = result.findings_by_pattern.get(pattern, 0) + 1
                elif isinstance(report, list):
                    result.total_findings = len(report)
                    result.aggregated_findings = len(report)
                    raw_findings = len(report)
                    for finding in report:
                        pattern = finding.get('pattern', 'unknown')
                        result.findings_by_pattern[pattern] = result.findings_by_pattern.get(pattern, 0) + 1
                else:
                    raw_findings = 0
        
        dedup_info = f" (raw: {raw_findings})" if raw_findings != result.total_findings else ""
        print(f"  Completed in {result.time_s:.1f}s, {result.total_findings} findings{dedup_info}")
        
    except Exception as e:
        result.status = "error"
        result.error = str(e)
        result.time_s = time.perf_counter() - t0
    
    return result


def run_multi_target_eval(
    targets: List[TargetConfig],
    run_dir: Path,
    skip_c2graph: bool = False,
    exclude_patterns: Optional[List[str]] = None,
) -> EvaluationSummary:
    """运行多目标评估"""
    print(f"\n{'='*70}")
    print(f"MULTI-TARGET EVALUATION")
    print(f"{'='*70}")
    print(f"Targets: {len(targets)}")
    print(f"Output: {run_dir}")
    print(f"Project root: {PROJECT_ROOT}")
    print(f"Linux checkout: {LINUX_GIT}")
    print(f"Specs dir: {SPECS_DIR}")
    if skip_c2graph:
        print("Mode: skip C2Graph, reuse existing CPG from Gremlin")
    if exclude_patterns:
        print(f"Excluded patterns: {', '.join(exclude_patterns)}")
    for t in targets:
        print(f"  - {t.module} @ {t.version[:12]} ({len(t.bug_ids)} bugs)")
    print()

    if not LINUX_GIT.exists():
        raise FileNotFoundError(
            f"Linux checkout not found: {LINUX_GIT}. "
            "Set CONCORD_LINUX_GIT to a local linux.git checkout."
        )
    
    summary = EvaluationSummary(
        timestamp=datetime.now().strftime("%Y%m%d_%H%M%S"),
        total_targets=len(targets),
        total_bugs=sum(len(t.bug_ids) for t in targets),
        total_recalled=0,
        overall_recall=0.0,
        total_findings=0,
        total_time_s=0.0,
    )
    
    for i, target in enumerate(targets, 1):
        print(f"\n[{i}/{len(targets)}] {target.module}")
        print(f"  Version: {target.version} ({target.version_date})")
        print(f"  Expected bugs: {len(target.bug_ids)}")
        if target.root_files_only:
            print(f"  Mode: root files only")
        
        # 切换 git 版本
        if not checkout_version(target.version):
            result = TargetResult(
                module=target.module,
                version=target.version,
                status="error",
                error="git checkout failed",
                expected_bugs=len(target.bug_ids),
            )
        else:
            module_dir = run_dir / target.module.replace('/', '_')
            result = run_detection(
                target,
                module_dir,
                skip_c2graph=skip_c2graph,
                exclude_patterns=exclude_patterns,
            )
        
        summary.results.append(result)
        summary.total_findings += result.total_findings
        summary.total_time_s += result.time_s
    
    # 恢复 git
    print("\nRestoring to master branch...")
    subprocess.run(['git', 'checkout', '-f', 'master'], cwd=LINUX_GIT, capture_output=True)
    
    # 保存汇总
    summary_file = run_dir / "summary.json"
    summary_dict = asdict(summary)
    with open(summary_file, "w") as f:
        json.dump(summary_dict, f, indent=2, ensure_ascii=False)
    
    # 打印汇总
    print(f"\n{'='*70}")
    print("EVALUATION SUMMARY")
    print(f"{'='*70}")
    print(f"Total targets: {summary.total_targets}")
    print(f"Total bugs: {summary.total_bugs}")
    print(f"Total findings: {summary.total_findings}")
    print(f"Total time: {summary.total_time_s:.1f}s ({summary.total_time_s/60:.1f}min)")
    print()
    print("Per-target results:")
    print(f"{'Module':<25} {'Status':<10} {'Bugs':<6} {'Findings':<10} {'Dedup':<8} {'Time':<10}")
    print("-" * 75)
    for r in summary.results:
        print(f"{r.module:<25} {r.status:<10} {r.expected_bugs:<6} {r.total_findings:<10} {r.aggregated_findings:<8} {r.time_s:.1f}s")
    
    print(f"\nResults saved to: {run_dir}")
    
    return summary


def main():
    import argparse
    parser = argparse.ArgumentParser(description='Multi-target ConCord Evaluation')
    parser.add_argument('--targets', nargs='+', help='Target modules to evaluate')
    parser.add_argument('--all', action='store_true', help='Evaluate all configured targets')
    parser.add_argument('--category', type=str, help='Filter by category (network, filesystem, drivers, kernel)')
    parser.add_argument('--list', action='store_true', help='List available targets')
    parser.add_argument('--output', type=str, help='Custom output directory name')
    parser.add_argument('--config', type=Path, default=MODULE_CONFIG_FILE,
                        help=f'Target config JSON file (default: {MODULE_CONFIG_FILE})')
    parser.add_argument('--skip-c2graph', action='store_true',
                        help='Reuse existing CPG from Gremlin instead of running local C2Graph')
    parser.add_argument('--exclude-pattern', action='append', default=[],
                        help='DSL pattern name to skip after loading specs (repeatable)')
    parser.add_argument('--include-datarace', action='store_true',
                        help='Do not apply the default DataRaceReadWrite exclusion')
    args = parser.parse_args()
    
    # 加载配置
    all_targets = load_target_configs(args.config)
    print(f"Config: {args.config}")
    
    if args.list:
        print("Available targets:")
        print(f"{'Module':<25} {'Category':<12} {'Bugs':<6} {'Version':<14} {'Date':<12}")
        print("-" * 75)
        for t in all_targets:
            print(f"{t.module:<25} {t.category:<12} {len(t.bug_ids):<6} {t.version[:12]:<14} {t.version_date:<12}")
        return
    
    # 选择目标
    if args.all:
        selected = all_targets
    elif args.targets:
        selected = [t for t in all_targets if t.module in args.targets]
        not_found = set(args.targets) - {t.module for t in selected}
        if not_found:
            print(f"Warning: targets not found: {not_found}")
            print("Use --list to see available targets")
        if not selected:
            return
    elif args.category:
        selected = [t for t in all_targets if t.category == args.category]
        if not selected:
            print(f"No targets found for category: {args.category}")
            return
    else:
        print("Please specify targets with --targets, --all, or --category")
        print("Use --list to see available targets")
        return
    
    # 创建输出目录
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    if args.output:
        run_dir = RESULTS_DIR / args.output
    else:
        run_dir = RESULTS_DIR / f"multi_eval_{timestamp}"
    run_dir.mkdir(parents=True, exist_ok=True)
    
    # 运行评估
    try:
        excluded_patterns = [] if args.include_datarace else list(DEFAULT_EXCLUDED_PATTERNS)
        excluded_patterns.extend(args.exclude_pattern)
        run_multi_target_eval(
            selected,
            run_dir,
            skip_c2graph=args.skip_c2graph,
            exclude_patterns=excluded_patterns,
        )
    except FileNotFoundError as e:
        print(f"ERROR: {e}")
        sys.exit(2)


if __name__ == "__main__":
    main()
