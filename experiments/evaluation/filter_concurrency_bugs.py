#!/usr/bin/env python3
"""
Filter non-concurrency bugs from the dataset and analyze why patterns miss concurrency bugs.

This script:
1. Reads the LLM recall analysis results
2. Filters out non-concurrency bugs from the module config
3. Generates a detailed analysis report of why patterns miss concurrency bugs
"""

import json
from pathlib import Path
from collections import defaultdict
from typing import Dict, List, Any, Tuple

# Paths
ANALYSIS_PATH = Path("/home/ConCord/experiments/evaluation/results/module_eval_20260311_234636/net_core/llm_recall_analysis_v2.json")
CONFIG_PATH = Path("/home/ConCord/experiments/evaluation/module_eval_config.json")
OUTPUT_CONFIG_PATH = Path("/home/ConCord/experiments/evaluation/module_eval_config_concurrency_only.json")
REPORT_PATH = Path("/home/ConCord/experiments/evaluation/PATTERN_MISS_ANALYSIS.md")


def load_analysis() -> Dict:
    """Load LLM recall analysis results."""
    with open(ANALYSIS_PATH) as f:
        return json.load(f)


def load_config() -> List[Dict]:
    """Load module evaluation config."""
    with open(CONFIG_PATH) as f:
        return json.load(f)


def filter_concurrency_bugs(analysis: Dict) -> Tuple[List[str], List[Dict], List[Dict]]:
    """
    Filter bug results into concurrency and non-concurrency bugs.
    
    Returns:
        - List of concurrency bug IDs
        - List of concurrency bug results
        - List of non-concurrency bug results
    """
    concurrency_bugs = []
    concurrency_results = []
    non_concurrency_results = []
    
    for result in analysis.get("bug_results", []):
        is_concurrency = result.get("is_concurrency_bug")
        if is_concurrency is True:
            concurrency_bugs.append(result["bug_id"])
            concurrency_results.append(result)
        elif is_concurrency is False:
            non_concurrency_results.append(result)
        else:
            # Unknown - treat as potentially concurrency
            concurrency_bugs.append(result["bug_id"])
            concurrency_results.append(result)
    
    return concurrency_bugs, concurrency_results, non_concurrency_results


def analyze_miss_reasons(concurrency_results: List[Dict]) -> Dict[str, Any]:
    """Analyze why patterns miss concurrency bugs."""
    
    # Group by miss reason
    miss_reasons = defaultdict(list)
    bug_types = defaultdict(list)
    suggested_patterns = defaultdict(list)
    
    unmatched = [r for r in concurrency_results if not r.get("matched")]
    matched = [r for r in concurrency_results if r.get("matched")]
    
    for result in unmatched:
        reason = result.get("miss_reason", "unknown")
        miss_reasons[reason].append(result)
        
        bug_type = result.get("bug_type", "unknown")
        bug_types[bug_type].append(result)
        
        suggested = result.get("suggested_pattern")
        if suggested:
            # Extract pattern category from suggestion
            suggested_patterns[bug_type].append({
                "bug_id": result["bug_id"],
                "title": result["title"],
                "suggested": suggested,
                "root_cause": result.get("bug_root_cause", ""),
            })
    
    return {
        "total_concurrency": len(concurrency_results),
        "matched": len(matched),
        "unmatched": len(unmatched),
        "recall_rate": len(matched) / len(concurrency_results) * 100 if concurrency_results else 0,
        "miss_reasons": {k: len(v) for k, v in miss_reasons.items()},
        "miss_reason_details": dict(miss_reasons),
        "bug_types": {k: len(v) for k, v in bug_types.items()},
        "suggested_patterns": dict(suggested_patterns),
        "matched_bugs": matched,
    }


def generate_report(analysis_result: Dict, non_concurrency: List[Dict]) -> str:
    """Generate detailed markdown report."""
    
    lines = [
        "# ConCord Pattern Miss Analysis Report",
        "",
        f"Generated from LLM recall analysis on net/core module.",
        "",
        "## 1. Dataset Filtering Summary",
        "",
        f"| Metric | Count |",
        f"|--------|-------|",
        f"| Original dataset | {analysis_result['total_concurrency'] + len(non_concurrency)} |",
        f"| Non-concurrency bugs (filtered out) | {len(non_concurrency)} |",
        f"| **Concurrency bugs (kept)** | **{analysis_result['total_concurrency']}** |",
        "",
        "## 2. Recall on Concurrency Bugs Only",
        "",
        f"| Metric | Value |",
        f"|--------|-------|",
        f"| Concurrency bugs | {analysis_result['total_concurrency']} |",
        f"| Matched by findings | {analysis_result['matched']} |",
        f"| Unmatched | {analysis_result['unmatched']} |",
        f"| **Recall rate** | **{analysis_result['recall_rate']:.1f}%** |",
        "",
        "## 3. Miss Reason Distribution",
        "",
        "| Reason | Count | Description |",
        "|--------|-------|-------------|",
    ]
    
    reason_descriptions = {
        "pattern_exists_but_missed": "Pattern type exists but location/semantic mismatch",
        "location_mismatch": "Pattern fires but at wrong location",
        "no_related_pattern": "No pattern for this concurrency bug type",
        "unknown": "Analysis failed or unclear",
    }
    
    for reason, count in sorted(analysis_result["miss_reasons"].items(), key=lambda x: -x[1]):
        desc = reason_descriptions.get(reason, reason)
        lines.append(f"| {reason} | {count} | {desc} |")
    
    lines.extend([
        "",
        "## 4. Unmatched Bug Type Distribution",
        "",
        "| Bug Type | Count |",
        "|----------|-------|",
    ])
    
    for bug_type, count in sorted(analysis_result["bug_types"].items(), key=lambda x: -x[1]):
        lines.append(f"| {bug_type} | {count} |")
    
    lines.extend([
        "",
        "## 5. Detailed Analysis: Why Patterns Miss Specific Bugs",
        "",
    ])
    
    # Group analysis by bug type
    for bug_type in ["deadlock", "uaf", "race", "atomicity", "ordering"]:
        bugs = analysis_result["miss_reason_details"].get("pattern_exists_but_missed", [])
        bugs += analysis_result["miss_reason_details"].get("location_mismatch", [])
        bugs += analysis_result["miss_reason_details"].get("no_related_pattern", [])
        
        type_bugs = [b for b in bugs if b.get("bug_type") == bug_type]
        if not type_bugs:
            continue
        
        lines.extend([
            f"### 5.{['deadlock', 'uaf', 'race', 'atomicity', 'ordering'].index(bug_type) + 1} {bug_type.upper()} Bugs ({len(type_bugs)} bugs)",
            "",
        ])
        
        # Show up to 5 examples per type
        for i, bug in enumerate(type_bugs[:5]):
            lines.extend([
                f"#### Example {i+1}: {bug['bug_id']}",
                f"**Title**: {bug['title']}",
                f"**Root Cause**: {bug.get('bug_root_cause', 'N/A')}",
                f"**Miss Reason**: {bug.get('miss_reason', 'N/A')}",
                f"**Suggested Pattern**: {bug.get('suggested_pattern', 'N/A')}",
                "",
                f"**Analysis**: {bug.get('analysis', 'N/A')[:500]}...",
                "",
                "---",
                "",
            ])
    
    lines.extend([
        "## 6. Suggested New Patterns by Bug Type",
        "",
    ])
    
    for bug_type, suggestions in analysis_result["suggested_patterns"].items():
        if not suggestions:
            continue
        lines.extend([
            f"### {bug_type.upper()} ({len(suggestions)} suggestions)",
            "",
        ])
        
        # Deduplicate and summarize suggestions
        pattern_categories = defaultdict(list)
        for s in suggestions:
            # Extract key pattern name from suggestion
            suggested = s["suggested"]
            if ":" in suggested:
                pattern_name = suggested.split(":")[0].strip()
            elif "-" in suggested:
                pattern_name = suggested.split("-")[0].strip()
            else:
                pattern_name = suggested[:50]
            pattern_categories[pattern_name].append(s)
        
        for pattern_name, examples in pattern_categories.items():
            lines.append(f"- **{pattern_name}** ({len(examples)} bugs)")
            for ex in examples[:2]:
                lines.append(f"  - {ex['bug_id']}: {ex['title'][:60]}...")
        lines.append("")
    
    lines.extend([
        "## 7. Non-Concurrency Bugs (Filtered Out)",
        "",
        "These bugs were identified as non-concurrency issues and removed from the dataset:",
        "",
        "| Bug ID | Title | Bug Type |",
        "|--------|-------|----------|",
    ])
    
    for bug in non_concurrency[:20]:  # Show first 20
        lines.append(f"| {bug['bug_id']} | {bug['title'][:50]}... | {bug.get('bug_type', 'N/A')} |")
    
    if len(non_concurrency) > 20:
        lines.append(f"| ... | ({len(non_concurrency) - 20} more) | ... |")
    
    lines.extend([
        "",
        "## 8. Matched Bugs (Success Cases)",
        "",
        "| Bug ID | Title | Matched Findings | Bug Type |",
        "|--------|-------|------------------|----------|",
    ])
    
    for bug in analysis_result["matched_bugs"]:
        findings = bug.get("matched_finding_ids", [])
        lines.append(f"| {bug['bug_id']} | {bug['title'][:40]}... | {findings} | {bug.get('bug_type', 'N/A')} |")
    
    return "\n".join(lines)


def update_config(config: List[Dict], concurrency_bug_ids: List[str], module: str = "net/core") -> List[Dict]:
    """Update module config to only include concurrency bugs."""
    new_config = []
    
    for cfg in config:
        if cfg["module"] == module:
            # Filter bug_ids to only concurrency bugs
            original_count = len(cfg["bug_ids"])
            filtered_ids = [bid for bid in cfg["bug_ids"] if bid in concurrency_bug_ids]
            
            new_cfg = cfg.copy()
            new_cfg["bug_ids"] = filtered_ids
            new_cfg["expected_bugs"] = len(filtered_ids)
            new_cfg["original_bugs"] = original_count
            new_cfg["filtered_non_concurrency"] = original_count - len(filtered_ids)
            new_config.append(new_cfg)
            
            print(f"Module {module}:")
            print(f"  Original bugs: {original_count}")
            print(f"  Concurrency bugs: {len(filtered_ids)}")
            print(f"  Filtered out: {original_count - len(filtered_ids)}")
        else:
            new_config.append(cfg)
    
    return new_config


def main():
    print("Loading analysis results...")
    analysis = load_analysis()
    
    print("Filtering concurrency bugs...")
    concurrency_ids, concurrency_results, non_concurrency = filter_concurrency_bugs(analysis)
    
    print(f"\nFiltering Results:")
    print(f"  Total bugs: {len(analysis['bug_results'])}")
    print(f"  Concurrency bugs: {len(concurrency_results)}")
    print(f"  Non-concurrency bugs: {len(non_concurrency)}")
    
    print("\nAnalyzing miss reasons...")
    analysis_result = analyze_miss_reasons(concurrency_results)
    
    print(f"\nRecall on Concurrency Bugs Only:")
    print(f"  Matched: {analysis_result['matched']}")
    print(f"  Unmatched: {analysis_result['unmatched']}")
    print(f"  Recall: {analysis_result['recall_rate']:.1f}%")
    
    print("\nMiss Reasons:")
    for reason, count in sorted(analysis_result["miss_reasons"].items(), key=lambda x: -x[1]):
        print(f"  {reason}: {count}")
    
    print("\nBug Types (unmatched):")
    for bug_type, count in sorted(analysis_result["bug_types"].items(), key=lambda x: -x[1]):
        print(f"  {bug_type}: {count}")
    
    print("\nGenerating report...")
    report = generate_report(analysis_result, non_concurrency)
    REPORT_PATH.write_text(report)
    print(f"Report saved to: {REPORT_PATH}")
    
    print("\nUpdating module config...")
    config = load_config()
    new_config = update_config(config, concurrency_ids)
    
    with open(OUTPUT_CONFIG_PATH, "w") as f:
        json.dump(new_config, f, indent=2)
    print(f"New config saved to: {OUTPUT_CONFIG_PATH}")


if __name__ == "__main__":
    main()
