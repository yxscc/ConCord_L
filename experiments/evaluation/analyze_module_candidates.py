#!/usr/bin/env python3
"""
分析候选模块，筛选有效的并发 bug 数据集。

筛选条件：
1. 所有修改都发生在同一模块中（非跨模块）
2. 在某个版本同时存在（考虑引入时间和修复时间）

数据源已用并发关键词筛选过，不再判断是否并发bug。
"""

import json
import re
import subprocess
from pathlib import Path
from datetime import datetime, timedelta
from collections import defaultdict
from typing import Dict, List, Optional, Tuple

BUG_REPORTS_DIR = Path("/home/ConCord/concurrency_bug_reports/syzbot")
MODULE_CONFIG_PATH = Path("/home/ConCord/experiments/evaluation/module_eval_config.json")
LINUX_GIT = Path("/home/ConCord/targets/linux.git")


def load_module_config() -> List[Dict]:
    """加载模块配置"""
    with open(MODULE_CONFIG_PATH) as f:
        return json.load(f)


def get_bug_info(bug_id: str) -> Dict:
    """获取 bug 详细信息"""
    bug_dir = BUG_REPORTS_DIR / bug_id
    info = {
        "bug_id": bug_id,
        "title": "",
        "fix_files": [],
        "intro_date": None,
        "fix_date": None,
    }
    
    summary_path = bug_dir / "summary.md"
    if summary_path.exists():
        try:
            content = summary_path.read_text()
            title_match = re.search(r'^## Title\s*\n(.+)', content, re.MULTILINE)
            if title_match:
                info["title"] = title_match.group(1).strip()
        except:
            pass
    
    # Load patch.diff for fix files and dates
    patch_path = bug_dir / "patch.diff"
    if patch_path.exists():
        try:
            patch_content = patch_path.read_text(errors='replace')
            
            # Extract fix files from diff headers
            fix_files = re.findall(r'diff --git a/(.+?) b/', patch_content)
            info["fix_files"] = list(set(fix_files))
            
            # Extract Fixes: tag to find intro commit
            fixes_match = re.search(r'Fixes:\s*([0-9a-f]+)', patch_content)
            if fixes_match:
                intro_commit = fixes_match.group(1)
                try:
                    result = subprocess.run(
                        ['git', 'log', '-1', '--format=%ci', intro_commit],
                        cwd=LINUX_GIT, capture_output=True, text=True, timeout=5
                    )
                    if result.returncode == 0 and result.stdout.strip():
                        info["intro_date"] = result.stdout.strip().split()[0]
                except:
                    pass
            
            # Extract fix date from patch
            date_match = re.search(r'^Date:\s*(.+)$', patch_content, re.MULTILINE)
            if date_match:
                try:
                    date_str = date_match.group(1).strip()
                    # Parse "Mon, 27 May 2025 19:41:52 +0800" or similar
                    for fmt in ["%a, %d %b %Y", "%Y-%m-%d"]:
                        try:
                            parsed = datetime.strptime(date_str[:len("Mon, 27 May 2025")], fmt)
                            info["fix_date"] = parsed.strftime("%Y-%m-%d")
                            break
                        except:
                            pass
                    # Fallback: extract date pattern
                    if not info["fix_date"]:
                        date_parts = re.search(r'(\d{1,2})\s+(\w+)\s+(\d{4})', date_str)
                        if date_parts:
                            day, month, year = date_parts.groups()
                            month_map = {"Jan": "01", "Feb": "02", "Mar": "03", "Apr": "04",
                                         "May": "05", "Jun": "06", "Jul": "07", "Aug": "08",
                                         "Sep": "09", "Oct": "10", "Nov": "11", "Dec": "12"}
                            if month in month_map:
                                info["fix_date"] = f"{year}-{month_map[month]}-{int(day):02d}"
                except:
                    pass
                    
        except:
            pass
    
    return info


def check_files_in_module(fix_files: List[str], module_path: str) -> Tuple[bool, List[str], List[str]]:
    """检查修复文件是否都在模块内"""
    in_module = []
    out_module = []
    
    # 允许的额外路径（头文件等）
    allowed_prefixes = [
        module_path + "/",
        "include/",  # 头文件通常可以接受
    ]
    
    for f in fix_files:
        is_in = False
        for prefix in allowed_prefixes:
            if f.startswith(prefix):
                is_in = True
                break
        
        if is_in:
            in_module.append(f)
        else:
            out_module.append(f)
    
    # 必须有模块内的文件，且模块外文件只能是头文件
    has_module_file = any(f.startswith(module_path + "/") for f in in_module)
    out_module_non_header = [f for f in out_module if not f.startswith("include/")]
    
    all_in_module = has_module_file and len(out_module_non_header) == 0
    return all_in_module, in_module, out_module


def find_best_version(bugs: List[Dict], module_path: str) -> Tuple[str, str, List[str]]:
    """找到能覆盖最多 bug 的版本"""
    dated_bugs = []
    for bug in bugs:
        intro = bug.get("intro_date")
        fix = bug.get("fix_date")
        if intro and fix:
            try:
                intro_dt = datetime.strptime(intro, "%Y-%m-%d")
                fix_dt = datetime.strptime(fix, "%Y-%m-%d")
                if intro_dt < fix_dt:  # 合理性检查
                    dated_bugs.append({
                        "bug_id": bug["bug_id"],
                        "intro": intro_dt,
                        "fix": fix_dt,
                    })
            except:
                pass
    
    if not dated_bugs:
        return "", "", []
    
    # 找最佳日期：最多 bugs 同时存在 (intro <= date < fix)
    all_dates = set()
    for b in dated_bugs:
        all_dates.add(b["intro"])
        all_dates.add(b["fix"])
        # 也尝试 fix 前一天
        all_dates.add(b["fix"] - timedelta(days=1))
    
    best_date = None
    best_count = 0
    best_bugs = []
    
    for check_date in sorted(all_dates):
        active = [b["bug_id"] for b in dated_bugs if b["intro"] <= check_date < b["fix"]]
        if len(active) > best_count:
            best_count = len(active)
            best_date = check_date
            best_bugs = active
    
    if not best_date:
        return "", "", []
    
    # 找该日期的 git commit
    date_str = best_date.strftime("%Y-%m-%d")
    try:
        result = subprocess.run(
            ['git', 'log', '-1', '--format=%H', f'--before={date_str}T23:59:59'],
            cwd=LINUX_GIT, capture_output=True, text=True, timeout=10
        )
        if result.returncode == 0 and result.stdout.strip():
            commit = result.stdout.strip()[:12]
            return commit, date_str, best_bugs
    except:
        pass
    
    return "", date_str, best_bugs


def analyze_module(module_entry: Dict) -> Dict:
    """分析单个模块 - 只检查单模块和版本"""
    module = module_entry["module"]
    bug_ids = module_entry.get("bug_ids", [])
    
    # 确定模块路径
    if "target_path" in module_entry:
        module_path = module_entry["target_path"]
    else:
        module_path = module
    
    result = {
        "module": module,
        "module_path": module_path,
        "total_bugs": len(bug_ids),
        "single_module_bugs": [],
        "cross_module_bugs": [],
        "no_patch_bugs": [],
    }
    
    for bug_id in bug_ids:
        info = get_bug_info(bug_id)
        
        # 检查是否有 patch
        if not info["fix_files"]:
            result["no_patch_bugs"].append({
                "bug_id": bug_id,
                "title": info["title"],
            })
            continue
        
        # 检查是否单模块
        all_in_module, in_files, out_files = check_files_in_module(info["fix_files"], module_path)
        
        bug_entry = {
            "bug_id": bug_id,
            "title": info["title"],
            "fix_files": info["fix_files"],
            "intro_date": info["intro_date"],
            "fix_date": info["fix_date"],
        }
        
        if all_in_module:
            result["single_module_bugs"].append(bug_entry)
        else:
            bug_entry["out_module_files"] = out_files
            result["cross_module_bugs"].append(bug_entry)
    
    # 为单模块 bugs 找最佳版本
    if result["single_module_bugs"]:
        commit, date, active_bugs = find_best_version(result["single_module_bugs"], module_path)
        result["suggested_version"] = commit
        result["suggested_date"] = date
        result["bugs_at_version"] = active_bugs
        result["valid_bug_count"] = len(active_bugs)
    else:
        result["valid_bug_count"] = 0
    
    return result


def main():
    import argparse
    parser = argparse.ArgumentParser(description="分析模块候选，筛选单模块 bug 并选择版本")
    parser.add_argument("--module", type=str, help="分析特定模块")
    parser.add_argument("--all", action="store_true", help="分析所有模块")
    parser.add_argument("--output", type=str, help="输出 JSON 文件")
    args = parser.parse_args()
    
    config = load_module_config()
    
    if args.module:
        modules = [e for e in config if e["module"] == args.module]
    elif args.all:
        modules = config
    else:
        modules = [e for e in config if e.get("bug_ids")]
    
    results = []
    
    print(f"\n{'='*70}")
    print(f"模块分析报告")
    print(f"{'='*70}")
    
    for entry in modules:
        result = analyze_module(entry)
        results.append(result)
        
        print(f"\n## {entry['module']}")
        print(f"   总 bugs: {result['total_bugs']}")
        print(f"   单模块: {len(result['single_module_bugs'])}")
        print(f"   跨模块: {len(result['cross_module_bugs'])}")
        print(f"   无补丁: {len(result['no_patch_bugs'])}")
        
        if result.get("suggested_version"):
            print(f"   建议版本: {result['suggested_version']} ({result['suggested_date']})")
            print(f"   该版本可覆盖: {len(result.get('bugs_at_version', []))} bugs")
        
        # 显示跨模块 bugs
        if result["cross_module_bugs"]:
            print(f"\n   跨模块 bugs:")
            for bug in result["cross_module_bugs"][:5]:
                out_files = bug.get("out_module_files", [])
                print(f"     - {bug['bug_id']}: {out_files[:2]}")
    
    # 汇总
    print(f"\n{'='*70}")
    print(f"汇总")
    print(f"{'='*70}")
    total_bugs = sum(r["total_bugs"] for r in results)
    total_single = sum(len(r["single_module_bugs"]) for r in results)
    total_cross = sum(len(r["cross_module_bugs"]) for r in results)
    total_valid = sum(r.get("valid_bug_count", 0) for r in results)
    
    print(f"总 bugs: {total_bugs}")
    print(f"单模块 bugs: {total_single} ({100*total_single/total_bugs:.1f}%)")
    print(f"跨模块 bugs: {total_cross} ({100*total_cross/total_bugs:.1f}%)")
    print(f"可用于评估 (版本内): {total_valid}")
    
    if args.output:
        with open(args.output, 'w') as f:
            json.dump(results, f, indent=2, ensure_ascii=False)
        print(f"\n结果已保存到: {args.output}")


if __name__ == "__main__":
    main()
