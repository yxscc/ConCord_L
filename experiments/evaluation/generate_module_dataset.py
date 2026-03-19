#!/usr/bin/env python3
"""
生成基于模块的评估数据集

策略：
1. 选择 bug 密集的模块
2. 找到一个版本，使得该版本包含尽可能多的未修复 bug
3. 生成 (模块, 版本, bug_list) 的数据集
4. 只需扫描几次，就能评估对大量 bug 的召回率
"""

import os
import json
import re
import subprocess
from pathlib import Path
from collections import defaultdict
from datetime import datetime

PROJECT_ROOT = Path("/home/ConCord")
BUG_REPORTS_DIR = PROJECT_ROOT / "concurrency_bug_reports" / "syzbot"
LINUX_GIT = PROJECT_ROOT / "targets" / "linux.git"
OUTPUT_DIR = PROJECT_ROOT / "experiments" / "evaluation"


def get_affected_files(bug_dir):
    """从 patch.diff 提取受影响的文件"""
    patch_file = bug_dir / "patch.diff"
    if not patch_file.exists():
        return []
    try:
        content = patch_file.read_text()
        files = re.findall(r'diff --git a/(.+?) b/', content)
        return list(set(files))
    except:
        return []


def get_module_from_files(files, level=2):
    """从文件列表提取模块路径"""
    modules = set()
    for f in files:
        if f.endswith('.c') or f.endswith('.h'):
            parts = f.split('/')
            if len(parts) >= level:
                module = '/'.join(parts[:level])
                if not module.startswith('include/'):
                    modules.add(module)
    return list(modules)


def get_fix_commit(metadata):
    """从 metadata 提取 fix commit"""
    try:
        refs = metadata.get('cve', {}).get('references', [])
        for ref in refs:
            url = ref.get('url', '')
            if 'commit' in url and ('torvalds' in url or 'kernel.org' in url):
                if 'id=' in url:
                    return url.split('id=')[-1][:40]
                elif '/commit/' in url:
                    return url.split('/commit/')[-1][:40]
    except:
        pass
    return None


def get_commit_timestamp(commit_hash):
    """获取 commit 的 Unix 时间戳"""
    try:
        result = subprocess.run(
            ['git', 'log', '-1', '--format=%ct', commit_hash],
            cwd=LINUX_GIT,
            capture_output=True,
            text=True,
            timeout=10
        )
        if result.returncode == 0:
            return int(result.stdout.strip())
    except:
        pass
    return None


def get_commit_date(commit_hash):
    """获取 commit 的日期字符串"""
    try:
        result = subprocess.run(
            ['git', 'log', '-1', '--format=%ci', commit_hash],
            cwd=LINUX_GIT,
            capture_output=True,
            text=True,
            timeout=10
        )
        if result.returncode == 0:
            return result.stdout.strip()[:10]
    except:
        pass
    return None


def get_bug_type(description):
    """从描述中提取 bug 类型"""
    desc_lower = description.lower()
    if 'use-after-free' in desc_lower or 'uaf' in desc_lower:
        return 'UAF'
    elif 'deadlock' in desc_lower:
        return 'Deadlock'
    elif 'data-race' in desc_lower or 'kcsan' in desc_lower:
        return 'DataRace'
    elif 'rcu' in desc_lower:
        return 'RCU'
    elif 'sleeping' in desc_lower or 'sleep' in desc_lower:
        return 'SleepInAtomic'
    elif 'warning' in desc_lower:
        return 'Warning'
    else:
        return 'Other'


def find_best_version(bugs_with_timestamps):
    """
    找到能覆盖最多 bug 的版本
    
    思路：选择一个时间点 T，使得 fix_time > T 的 bug 数量最多
    即选择最早的 fix commit 之前的版本
    """
    if not bugs_with_timestamps:
        return None, []
    
    # 按 fix 时间戳排序
    sorted_bugs = sorted(bugs_with_timestamps, key=lambda x: x['fix_timestamp'])
    
    # 选择中位数位置的 commit，这样能覆盖约一半的 bug
    # 或者选择更早的位置以覆盖更多 bug
    
    # 策略：找一个能覆盖最多 bug 的时间点
    # 我们选择第 25% 位置的 commit，这样能覆盖 75% 的 bug
    idx = len(sorted_bugs) // 4
    if idx == 0:
        idx = 1
    
    pivot_bug = sorted_bugs[idx]
    pivot_timestamp = pivot_bug['fix_timestamp']
    
    # 所有 fix_timestamp >= pivot_timestamp 的 bug 在 pivot 之前的版本都存在
    covered_bugs = [b for b in sorted_bugs if b['fix_timestamp'] >= pivot_timestamp]
    
    return pivot_bug['fix_commit'], covered_bugs


def collect_all_bugs():
    """收集所有 bug 信息"""
    bugs = []
    bug_dirs = list(BUG_REPORTS_DIR.iterdir())
    
    for bug_dir in bug_dirs:
        if not bug_dir.is_dir():
            continue
        
        bug_id = bug_dir.name
        metadata_file = bug_dir / "metadata.json"
        
        if not metadata_file.exists():
            continue
        
        try:
            metadata = json.loads(metadata_file.read_text())
        except:
            continue
        
        affected_files = get_affected_files(bug_dir)
        if not affected_files:
            continue
        
        modules = get_module_from_files(affected_files)
        fix_commit = get_fix_commit(metadata)
        
        if not fix_commit:
            continue
        
        # 获取 bug 描述
        desc = ""
        try:
            descs = metadata.get('cve', {}).get('descriptions', [])
            if descs:
                desc = descs[0].get('value', '')
        except:
            pass
        
        bugs.append({
            'bug_id': bug_id,
            'modules': modules,
            'files': affected_files,
            'fix_commit': fix_commit,
            'description': desc,
            'bug_type': get_bug_type(desc),
        })
    
    return bugs


def main():
    print("=" * 70)
    print("Generating Module-Based Evaluation Dataset")
    print("=" * 70)
    
    # 收集所有 bug
    print("\n[Step 1] Collecting bugs...")
    all_bugs = collect_all_bugs()
    print(f"  Total bugs with fix commit: {len(all_bugs)}")
    
    # 按模块分组
    print("\n[Step 2] Grouping by module...")
    module_bugs = defaultdict(list)
    for bug in all_bugs:
        for module in bug['modules']:
            module_bugs[module].append(bug)
    
    # 选择 top 模块
    sorted_modules = sorted(module_bugs.items(), key=lambda x: -len(x[1]))
    
    print(f"\n  Top 10 modules:")
    for module, bugs in sorted_modules[:10]:
        print(f"    {module}: {len(bugs)} bugs")
    
    # 为每个 top 模块找最佳版本
    print("\n[Step 3] Finding best versions for each module...")
    
    dataset = []
    
    for module, bugs in sorted_modules[:10]:
        print(f"\n  Processing: {module} ({len(bugs)} bugs)")
        
        # 获取每个 bug 的 fix timestamp
        bugs_with_ts = []
        for bug in bugs:
            ts = get_commit_timestamp(bug['fix_commit'])
            if ts:
                bug_copy = bug.copy()
                bug_copy['fix_timestamp'] = ts
                bug_copy['fix_date'] = get_commit_date(bug['fix_commit'])
                bugs_with_ts.append(bug_copy)
        
        if len(bugs_with_ts) < 5:
            print(f"    Skipping: too few bugs with valid timestamps")
            continue
        
        # 找最佳版本
        pivot_commit, covered_bugs = find_best_version(bugs_with_ts)
        
        if not covered_bugs:
            continue
        
        # 获取 pivot commit 之前的版本
        try:
            result = subprocess.run(
                ['git', 'rev-parse', f'{pivot_commit}^'],
                cwd=LINUX_GIT,
                capture_output=True,
                text=True,
                timeout=10
            )
            if result.returncode == 0:
                target_version = result.stdout.strip()[:12]
            else:
                target_version = pivot_commit[:12] + "^"
        except:
            target_version = pivot_commit[:12] + "^"
        
        pivot_date = get_commit_date(pivot_commit)
        
        # 统计 bug 类型分布
        type_dist = defaultdict(int)
        for bug in covered_bugs:
            type_dist[bug['bug_type']] += 1
        
        entry = {
            'module': module,
            'target_version': target_version,
            'pivot_commit': pivot_commit[:12],
            'pivot_date': pivot_date,
            'total_bugs_in_module': len(bugs),
            'covered_bugs': len(covered_bugs),
            'bug_type_distribution': dict(type_dist),
            'bugs': [{
                'bug_id': b['bug_id'],
                'fix_commit': b['fix_commit'][:12],
                'fix_date': b['fix_date'],
                'bug_type': b['bug_type'],
                'description': b['description'][:100],
                'files': b['files'][:5],
            } for b in covered_bugs],
        }
        
        dataset.append(entry)
        
        print(f"    Target version: {target_version} (before {pivot_date})")
        print(f"    Covered bugs: {len(covered_bugs)}/{len(bugs)}")
        print(f"    Bug types: {dict(type_dist)}")
    
    # 生成汇总
    print("\n" + "=" * 70)
    print("DATASET SUMMARY")
    print("=" * 70)
    
    total_covered = sum(e['covered_bugs'] for e in dataset)
    total_scans = len(dataset)
    
    print(f"\n  Total modules: {total_scans}")
    print(f"  Total bugs covered: {total_covered}")
    print(f"  Average bugs per scan: {total_covered / total_scans:.1f}")
    print(f"\n  Efficiency: {total_covered} bugs with only {total_scans} scans")
    print(f"  (vs {total_covered} scans with per-bug approach)")
    
    # 保存数据集
    output = {
        'generated_at': datetime.now().isoformat(),
        'description': 'Module-based evaluation dataset for ConCord',
        'strategy': 'For each module, find a version that contains maximum unfixed bugs',
        'summary': {
            'total_modules': total_scans,
            'total_bugs_covered': total_covered,
            'avg_bugs_per_scan': round(total_covered / total_scans, 1),
        },
        'modules': dataset,
    }
    
    output_file = OUTPUT_DIR / "module_dataset.json"
    with open(output_file, 'w') as f:
        json.dump(output, f, indent=2, ensure_ascii=False)
    
    print(f"\n  Dataset saved to: {output_file}")
    
    # 生成简洁的评估配置
    eval_config = []
    for entry in dataset:
        eval_config.append({
            'module': entry['module'],
            'version': entry['target_version'],
            'expected_bugs': entry['covered_bugs'],
            'bug_ids': [b['bug_id'] for b in entry['bugs']],
        })
    
    config_file = OUTPUT_DIR / "module_eval_config.json"
    with open(config_file, 'w') as f:
        json.dump(eval_config, f, indent=2)
    
    print(f"  Eval config saved to: {config_file}")
    
    # 打印详细信息
    print("\n" + "=" * 70)
    print("DETAILED MODULE INFO")
    print("=" * 70)
    
    for entry in dataset:
        print(f"\n### {entry['module']}")
        print(f"  Version: {entry['target_version']} (before {entry['pivot_date']})")
        print(f"  Bugs: {entry['covered_bugs']}")
        print(f"  Types: {entry['bug_type_distribution']}")


if __name__ == "__main__":
    main()
