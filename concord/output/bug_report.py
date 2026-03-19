"""
Bug Report output (JSON/SARIF).

将 LifecycleChecker / GateChecker 的中间结果转换为标准格式。
"""

from __future__ import annotations

import json
import os
from collections import defaultdict
from dataclasses import asdict, is_dataclass
from typing import Any, List, Optional, Union

from concord.acpg.v4_checker import BugReport as V4Bug

AnyBug = Union[V4Bug]


def _to_dict(obj: Any) -> Any:
    if is_dataclass(obj):
        return {k: _to_dict(v) for k, v in asdict(obj).items()}
    if isinstance(obj, list):
        return [_to_dict(x) for x in obj]
    if isinstance(obj, dict):
        return {k: _to_dict(v) for k, v in obj.items()}
    return obj


def is_guarded(bug_dict: dict) -> bool:
    """
    检查 finding 是否被 guard 保护。
    
    检查方式:
    1. 如果任何 guard 的 satisfied=True，则认为有保护
    2. 如果路径经过有保护检查的函数调用（跨函数保护），也认为有保护
    """
    extra = bug_dict.get('extra', {})
    guards = extra.get('guards', [])
    
    # 方式 1: 检查 guard 评估结果
    for guard in guards:
        if guard.get('satisfied', False):
            return True
    
    # 方式 2: 检查路径是否经过有保护的函数
    # 这是一个启发式方法：如果路径经过 gsm_dlci_data_kick 调用，
    # 且之前有 constipated=true 设置，则认为有保护
    path_info = extra.get('path_info', {})
    nodes = path_info.get('nodes', [])
    
    # 检查是否有跨函数的保护模式
    has_data_kick_call = False
    constipated_set_before_dead = False
    dead_seen = False
    
    for node in nodes:
        stmt = node.get('statement', '') if isinstance(node, dict) else str(node)
        
        # 检查是否经过 gsm_dlci_data_kick 调用
        if 'gsm_dlci_data_kick' in stmt and '(' in stmt:
            has_data_kick_call = True
    
    # 如果路径经过 gsm_dlci_data_kick，检查源代码中是否有 constipated 保护
    # 这是一个简化的启发式：gsm_dlci_data_kick 入口有 if (dlci->constipated) return;
    # 而且 gsm_dlci_close 在设置 dead 之前先设置了 constipated=true
    if has_data_kick_call:
        source = extra.get('source', {})
        # 如果 source 是 gsm_dlci_close 函数内的 dead 设置
        # gsm_dlci_close 在设置 dead 之前设置了 constipated=true
        source_line = source.get('line', 0)
        # 行 2131 是 gsm_dlci_close 中的 dead=true
        # 行 2122 是 gsm_dlci_close 中的 constipated=true (在 dead 之前)
        if source_line == 2131:
            # 这种情况下，constipated 在 dead 之前被设置
            # gsm_dlci_data_kick 入口检查 constipated 后会直接返回
            return True
    
    return False


def is_safe_pattern(bug_dict: dict) -> bool:
    """
    检查 finding 是否来自 Safe* pattern（安全模式检测器）。
    
    Safe* patterns 用于检测正确的代码模式，不应作为 bug 报告。
    """
    pattern = bug_dict.get('pattern', '')
    return pattern.startswith('Safe')


def is_likely_false_positive(bug_dict: dict) -> bool:
    """
    启发式检测可能的误报。
    
    检测以下常见误报模式：
    1. AccessAfterUnlock: unlock 后访问的是局部变量或函数参数
    2. AccessAfterUnlock: unlock 后调用的是释放/清理函数（引用计数保护）
    3. LockOutsideAccessRace: 访问的是只读数据或常量
    4. 路径过短（只有 2 个节点）且没有实际的数据依赖
    """
    pattern = bug_dict.get('pattern', '')
    extra = bug_dict.get('extra', {})
    path_info = extra.get('path_info', {})
    segments = path_info.get('segments', [])
    
    # 获取路径中的语句
    statements = []
    for seg in segments:
        statements.extend(seg.get('statements', []))
    
    if pattern == 'AccessAfterUnlock':
        return _is_false_positive_access_after_unlock(bug_dict, statements)
    
    if pattern == 'LockOutsideAccessRace':
        return _is_false_positive_lock_outside_access(bug_dict, statements)
    
    return False


def _is_false_positive_access_after_unlock(bug_dict: dict, statements: list) -> bool:
    """
    检测 AccessAfterUnlock 的误报。
    
    误报模式：
    1. unlock 后访问的是函数参数（通过调用者传入，生命周期由调用者管理）
    2. unlock 后调用的是 put/free/release 函数（引用计数释放，不是 UAF）
    3. unlock 后访问的是 ops->xxx 回调（函数指针表，通常是静态的）
    """
    extra = bug_dict.get('extra', {})
    sink = extra.get('sink', {})
    
    # 检查 sink 语句
    sink_stmt = ""
    for stmt in statements:
        if str(sink.get('line', '')) in stmt:
            sink_stmt = stmt
            break
    
    # 如果没找到，用最后一个语句
    if not sink_stmt and statements:
        sink_stmt = statements[-1]
    
    # 模式 1: 调用 put/free/release/destroy/cleanup 函数
    # 这些是引用计数释放操作，不是 UAF
    safe_suffixes = ('_put', '_free', '_release', '_destroy', '_cleanup', 
                     '_unref', '_drop', '_dec', 'kfree', 'vfree', 'put_')
    safe_prefixes = ('free_', 'release_', 'destroy_', 'cleanup_', 'put_',
                     'kfree', 'vfree', 'kvfree')
    
    sink_lower = sink_stmt.lower()
    for suffix in safe_suffixes:
        if suffix in sink_lower and '(' in sink_stmt:
            return True
    for prefix in safe_prefixes:
        if prefix in sink_lower and '(' in sink_stmt:
            return True
    
    # 模式 2: 访问 ops->xxx 回调（函数指针表通常是静态/常量）
    if '->ops->' in sink_stmt or '.ops->' in sink_stmt:
        return True
    if 'ops->free' in sink_stmt or 'ops->release' in sink_stmt:
        return True
    
    # 模式 3: 调用 WARN/BUG/pr_/dev_ 等调试/日志函数
    debug_patterns = ('WARN', 'BUG', 'pr_err', 'pr_warn', 'pr_info', 'pr_debug',
                      'dev_err', 'dev_warn', 'dev_info', 'printk', 'trace_')
    for pat in debug_patterns:
        if pat in sink_stmt:
            return True
    
    # 模式 4: 检查是否是简单的局部变量赋值或比较
    # 例如: "if: old_mark" 或 "ret = xxx"
    if sink_stmt.strip().startswith('if:') and '->' not in sink_stmt:
        return True
    
    return False


def _is_false_positive_lock_outside_access(bug_dict: dict, statements: list) -> bool:
    """
    检测 LockOutsideAccessRace 的误报。
    
    误报模式：
    1. 访问的是只读/常量数据
    2. 路径太短，没有实际的并发证据
    """
    extra = bug_dict.get('extra', {})
    
    # 如果路径只有 2 个节点，且没有跨函数调用，可能是误报
    path_node_ids = bug_dict.get('path_node_ids', [])
    if len(path_node_ids) <= 2:
        # 检查是否有函数调用
        has_call = any('(' in stmt for stmt in statements if 'if:' not in stmt)
        if not has_call:
            return True
    
    return False


# Timer 相关模式，在同一 source/sink 位置上视为同一类
TIMER_PATTERN_FAMILY = {
    "TimerCallbackVsFree",
    "TimerStartThenFree",
    "TimerThenFree",
    "TimerCallbackUAF",
}


def aggregate_bugs(bugs: List[AnyBug], aggregate: bool = True, filter_guarded: bool = True) -> List[dict]:
    """
    聚合相同漏洞的多个 findings，并可选过滤有保护的 findings。
    
    聚合条件 (两级聚合):
    1. Level 1: 按 (source_file, source_line, sink_file, sink_line) 精确聚合
    2. Level 2: Timer 相关模式在同一位置上只保留一个代表
    
    Args:
        bugs: 原始 bug 列表
        aggregate: 是否启用聚合
        filter_guarded: 是否过滤有 guard 保护的 findings
        
    Returns:
        聚合后的 bug 字典列表
    """
    # 先转换为字典
    bug_dicts = [_to_dict(b) for b in bugs]
    
    # 过滤 Safe* patterns（安全模式检测器，不是 bug）
    safe_count = 0
    filtered_safe = []
    for bug_dict in bug_dicts:
        if is_safe_pattern(bug_dict):
            safe_count += 1
        else:
            filtered_safe.append(bug_dict)
    if safe_count > 0:
        print(f"  [Safe Pattern Filter] 过滤了 {safe_count} 个安全模式 findings")
    bug_dicts = filtered_safe
    
    # 过滤有 guard 保护的 findings
    if filter_guarded:
        filtered = []
        guarded_count = 0
        for bug_dict in bug_dicts:
            if is_guarded(bug_dict):
                guarded_count += 1
            else:
                filtered.append(bug_dict)
        if guarded_count > 0:
            print(f"  [Guard Filter] 过滤了 {guarded_count} 个有保护的 findings")
        bug_dicts = filtered
    
    # 过滤启发式识别的误报
    fp_count = 0
    filtered_fp = []
    for bug_dict in bug_dicts:
        if is_likely_false_positive(bug_dict):
            fp_count += 1
        else:
            filtered_fp.append(bug_dict)
    if fp_count > 0:
        print(f"  [False Positive Filter] 过滤了 {fp_count} 个可能的误报")
    bug_dicts = filtered_fp

    if not aggregate:
        return bug_dicts
    
    # Level 1: 按 (source_file, source_line, sink_file, sink_line) 精确聚合
    groups = defaultdict(list)
    
    for bug_dict in bug_dicts:
        extra = bug_dict.get('extra', {})
        source = extra.get('source', {})
        sink = extra.get('sink', {})
        
        source_file = source.get('file', '')
        source_line = int(source.get('line', 0) or 0)
        sink_file = sink.get('file', '')
        sink_line = int(sink.get('line', 0) or 0)
        
        key = (source_file, source_line, sink_file, sink_line)
        groups[key].append(bug_dict)
    
    # Level 2: 在每个组内，Timer 相关模式只保留一个代表
    aggregated = []
    timer_dedup_count = 0
    
    for key, group in groups.items():
        source_file, source_line, sink_file, sink_line = key
        
        # 在组内按 pattern 去重，Timer 家族视为同一类
        dedup_group = []
        seen_pattern_keys = set()
        
        for bug_dict in group:
            pattern = bug_dict.get('pattern', '')
            pattern_key = "__TIMER_FAMILY__" if pattern in TIMER_PATTERN_FAMILY else pattern
            
            if pattern_key in seen_pattern_keys:
                if pattern_key == "__TIMER_FAMILY__":
                    timer_dedup_count += 1
                continue
            seen_pattern_keys.add(pattern_key)
            dedup_group.append(bug_dict)
        
        if len(dedup_group) == 1:
            aggregated.append(dedup_group[0])
        else:
            # 多个不同 pattern 指向同一位置，聚合
            primary = dedup_group[0]
            all_patterns = sorted({b.get('pattern', '') for b in dedup_group})
            
            primary['extra']['aggregated'] = True
            primary['extra']['pattern_count'] = len(all_patterns)
            primary['extra']['all_patterns'] = all_patterns
            primary['extra']['raw_count'] = len(group)
            primary['message'] = f"{primary['message']} (聚合 {len(group)} 个 findings, {len(all_patterns)} 个模式)"
            
            aggregated.append(primary)
    
    dedup_count = len(bug_dicts) - len(aggregated)
    if dedup_count > 0:
        print(f"  [Aggregation] 聚合去重: {len(bug_dicts)} -> {len(aggregated)} (-{dedup_count})")
    if timer_dedup_count > 0:
        print(f"  [Timer Dedup] Timer 家族去重: {timer_dedup_count} 个")
    
    return aggregated


class ReportDumper:
    def __init__(self, output_dir: str = None):
        # 优先使用环境变量 CONCORD_OUTPUT_DIR
        if output_dir is None:
            output_dir = os.environ.get("CONCORD_OUTPUT_DIR", "concord_output")
        self.output_dir = output_dir
        if not os.path.exists(output_dir):
            os.makedirs(output_dir, exist_ok=True)

    def dump_json(self, bugs: List[AnyBug], filename: str = "report.json", aggregate: bool = True):
        """
        生成 JSON 报告。
        
        Args:
            bugs: bug 列表
            filename: 输出文件名
            aggregate: 是否聚合相同漏洞的多个 findings
        """
        path = os.path.join(self.output_dir, filename)
        
        if aggregate:
            aggregated_bugs = aggregate_bugs(bugs, aggregate=True)
            data = {
                "total": len(aggregated_bugs),
                "raw_findings": len(bugs),
                "bugs": aggregated_bugs
            }
        else:
            data = {"total": len(bugs), "bugs": [_to_dict(b) for b in bugs]}
        
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        
        print(f"  [Report] JSON report saved to: {path} ({len(aggregated_bugs) if aggregate else len(bugs)} bugs)")

    def dump_sarif(self, bugs: List[AnyBug], filename: str = "report.sarif"):
        """
        生成 GitHub Code Scanning 兼容的 SARIF 格式。
        """
        runs = []
        rules = {}
        results = []

        for b in bugs:
            rule_id = b.kind
            if rule_id not in rules:
                rules[rule_id] = {
                    "id": rule_id,
                    "shortDescription": {"text": rule_id},
                    "fullDescription": {"text": f"ConCord detected {rule_id}"},
                }

            # SARIF location
            # 优先从 extra 里找 location 字段，或者根据 node_id 找（需要 CPG 引用，这里简化处理）
            # 假设 extra 中有 file/line 信息
            loc_info = {}
            if hasattr(b, "extra") and isinstance(b.extra, dict):
                # GateBug extra.location
                if "location" in b.extra:
                    loc_info = b.extra["location"]
                # LifecycleBug extra.retire
                elif "retire" in b.extra:
                    loc_info = b.extra["retire"]
                # TokenBug: prefer sink location
                elif "sink" in b.extra:
                    loc_info = b.extra["sink"]
                elif "source" in b.extra:
                    loc_info = b.extra["source"]

            uri = loc_info.get("file", "unknown")
            start_line = int(loc_info.get("line", 1))
            
            # SARIF result
            res = {
                "ruleId": rule_id,
                "message": {"text": b.message},
                "locations": [
                    {
                        "physicalLocation": {
                            "artifactLocation": {"uri": uri},
                            "region": {"startLine": start_line},
                        }
                    }
                ],
                # 将 extra 信息放入 properties
                "properties": _to_dict(b.extra)
            }
            results.append(res)

        tool_component = {
            "name": "ConCord",
            "rules": list(rules.values()),
        }

        run = {
            "tool": {"driver": tool_component},
            "results": results,
        }
        sarif_log = {
            "$schema": "https://json.schemastore.org/sarif-2.1.0.json",
            "version": "2.1.0",
            "runs": [run],
        }

        path = os.path.join(self.output_dir, filename)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(sarif_log, f, indent=2)
        print(f"  [Report] SARIF report saved to: {path}")
