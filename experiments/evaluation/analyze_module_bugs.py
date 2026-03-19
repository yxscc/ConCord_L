#!/usr/bin/env python3
"""
分析 concurrency_bug_reports 数据集中 Linux bug 的模块和版本分布
目标：找出 bug 密集的模块，以及能覆盖多个 bug 的版本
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


def get_module_from_files(files):
    """从文件列表提取模块路径（取前两级目录）"""
    modules = set()
    for f in files:
        if f.endswith('.c') or f.endswith('.h'):
            parts = f.split('/')
            if len(parts) >= 2:
                # 取前两级目录作为模块
                module = '/'.join(parts[:2])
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
                # 提取 commit hash
                if 'id=' in url:
                    return url.split('id=')[-1][:40]
                elif '/commit/' in url:
                    return url.split('/commit/')[-1][:40]
    except:
        pass
    return None


def get_commit_date(commit_hash):
    """获取 commit 的日期"""
    try:
        result = subprocess.run(
            ['git', 'log', '-1', '--format=%ci', commit_hash],
            cwd=LINUX_GIT,
            capture_output=True,
            text=True,
            timeout=10
        )
        if result.returncode == 0:
            return result.stdout.strip()
    except:
        pass
    return None


def get_commit_before(commit_hash):
    """获取某个 commit 之前的一个 commit（即 bug 存在的版本）"""
    try:
        result = subprocess.run(
            ['git', 'rev-parse', f'{commit_hash}^'],
            cwd=LINUX_GIT,
            capture_output=True,
            text=True,
            timeout=10
        )
        if result.returncode == 0:
            return result.stdout.strip()[:12]
    except:
        pass
    return None


def main():
    print("=" * 70)
    print("ConCord Bug Dataset Analysis - Module & Version Distribution")
    print("=" * 70)
    
    # 收集所有 bug 信息
    bugs = []
    bug_dirs = list(BUG_REPORTS_DIR.iterdir())
    print(f"\nScanning {len(bug_dirs)} bug directories...")
    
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
            'description': desc[:100],
        })
    
    print(f"Collected {len(bugs)} bugs with valid data")
    
    # 按模块统计
    module_bugs = defaultdict(list)
    for bug in bugs:
        for module in bug['modules']:
            module_bugs[module].append(bug)
    
    # 排序：按 bug 数量降序
    sorted_modules = sorted(module_bugs.items(), key=lambda x: -len(x[1]))
    
    print("\n" + "=" * 70)
    print("TOP 30 MODULES BY BUG COUNT")
    print("=" * 70)
    print(f"{'Module':<40} {'Bugs':>6}")
    print("-" * 50)
    for module, module_bug_list in sorted_modules[:30]:
        print(f"{module:<40} {len(module_bug_list):>6}")
    
    # 分析 top 模块的详细信息
    print("\n" + "=" * 70)
    print("DETAILED ANALYSIS OF TOP MODULES")
    print("=" * 70)
    
    results = []
    
    for module, module_bug_list in sorted_modules[:10]:
        print(f"\n### {module} ({len(module_bug_list)} bugs)")
        
        # 收集有 fix commit 的 bug
        bugs_with_fix = [b for b in module_bug_list if b['fix_commit']]
        print(f"  Bugs with fix commit: {len(bugs_with_fix)}")
        
        if not bugs_with_fix:
            continue
        
        # 获取 fix commit 日期，按时间排序
        for bug in bugs_with_fix[:5]:
            fix_date = get_commit_date(bug['fix_commit'])
            bug['fix_date'] = fix_date
            print(f"  - {bug['bug_id'][:30]}: {bug['fix_commit'][:12]} ({fix_date[:10] if fix_date else 'N/A'})")
            print(f"    {bug['description'][:60]}...")
        
        results.append({
            'module': module,
            'total_bugs': len(module_bug_list),
            'bugs_with_fix': len(bugs_with_fix),
            'bugs': bugs_with_fix[:20],
        })
    
    # 找出能覆盖多个 bug 的版本
    print("\n" + "=" * 70)
    print("FINDING VERSIONS WITH MULTIPLE BUGS")
    print("=" * 70)
    
    # 选择 drivers/net 作为示例
    target_module = "drivers/net"
    if target_module in module_bugs:
        module_bug_list = module_bugs[target_module]
        bugs_with_fix = [b for b in module_bug_list if b['fix_commit']]
        
        print(f"\nModule: {target_module}")
        print(f"Total bugs: {len(module_bug_list)}, with fix commit: {len(bugs_with_fix)}")
        
        # 获取所有 fix commit 的日期
        fix_commits = []
        for bug in bugs_with_fix:
            fix_date = get_commit_date(bug['fix_commit'])
            if fix_date:
                fix_commits.append({
                    'bug_id': bug['bug_id'],
                    'fix_commit': bug['fix_commit'],
                    'fix_date': fix_date,
                    'description': bug['description'],
                })
        
        # 按日期排序
        fix_commits.sort(key=lambda x: x['fix_date'])
        
        print(f"\nFix commits sorted by date:")
        for i, fc in enumerate(fix_commits[:20]):
            print(f"  {i+1}. {fc['fix_date'][:10]} {fc['fix_commit'][:12]} {fc['bug_id'][:25]}")
        
        # 找一个时间点，使得之后有多个 fix commit（即该时间点这些 bug 都存在）
        print(f"\n--- Candidate versions for evaluation ---")
        
        # 选择中间的一个时间点
        if len(fix_commits) >= 5:
            mid_idx = len(fix_commits) // 2
            candidate_commit = fix_commits[mid_idx]['fix_commit']
            candidate_date = fix_commits[mid_idx]['fix_date']
            
            # 这个 commit 之前的版本，后面的 bug 都存在
            bugs_after = fix_commits[mid_idx:]
            
            print(f"\nIf we use version before {candidate_commit[:12]} ({candidate_date[:10]}):")
            print(f"  {len(bugs_after)} bugs would exist in that version:")
            for bug in bugs_after[:10]:
                print(f"    - {bug['bug_id']}: {bug['description'][:50]}...")
    
    # 保存结果
    output_file = PROJECT_ROOT / "experiments" / "evaluation" / "module_analysis.json"
    with open(output_file, 'w') as f:
        json.dump({
            'timestamp': datetime.now().isoformat(),
            'total_bugs': len(bugs),
            'modules': [{'module': m, 'bug_count': len(b)} for m, b in sorted_modules[:50]],
            'detailed_results': results,
        }, f, indent=2, ensure_ascii=False)
    
    print(f"\n\nResults saved to: {output_file}")


if __name__ == "__main__":
    main()
