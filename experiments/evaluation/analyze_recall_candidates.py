#!/usr/bin/env python3
"""
Recall-review triage for ConGQL evaluation outputs.

This is intentionally not an oracle. It creates a compact review surface for
pattern-optimization loops by matching expected bugs to findings using:
  - patch-touched files,
  - bug title / patch keywords,
  - source/sink statements and pattern names.

The static/heuristic scores are only triage signals. The final TP/FP decision
should be made by a reviewer reading the vulnerability report and the candidate
warning semantics.
"""

from __future__ import annotations

import argparse
import json
import re
from collections import Counter, defaultdict
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Any


DEFAULT_CONFIG = Path("experiments/evaluation/configs/paper_8module_eligible_config.json")
DEFAULT_BUG_DIR = Path("/home/ConCord/concurrency_bug_reports/syzbot")


STOPWORDS = {
    "the", "and", "for", "with", "from", "that", "this", "into", "after", "before",
    "kernel", "linux", "syzbot", "bug", "fix", "fixed", "warning", "kasan", "use",
    "after", "free", "read", "write", "race", "data", "null", "pointer", "general",
    "protection", "issue", "crash", "possible", "invalid", "memory", "address",
}


PATTERN_HINTS = {
    "timer": {"timer", "del_timer", "mod_timer", "setup_timer", "timer_setup", "callback"},
    "rcu": {"rcu", "call_rcu", "synchronize_rcu", "rcu_dereference", "kfree_rcu"},
    "work": {"work", "workqueue", "queue_work", "flush_work", "cancel_work"},
    "lock": {"lock", "mutex", "spin", "rwsem", "semaphore", "unlock", "deadlock"},
    "sound": {"snd", "alsa", "seq", "control", "ctl", "midi"},
    "net": {"net", "sock", "dev", "l2tp", "tipc", "xfrm", "sctp", "packet"},
    "lifecycle": {"free", "kfree", "destroy", "release", "delete", "remove", "put"},
    "publish": {"publish", "init", "register", "list_add", "hlist_add", "insert"},
}


@dataclass
class BugInfo:
    bug_id: str
    title: str
    crash_type: str
    patch_files: list[str]
    patch_functions: list[str]
    patch_old_ranges: dict[str, list[tuple[int, int]]]
    title_functions: list[str]
    keywords: list[str]
    report_excerpt: str
    patch_subject: str
    has_report: bool


@dataclass
class Candidate:
    finding_id: int
    score: int
    detector_score: int
    reasons: list[str]
    pattern: str
    predicate: str
    source: str
    sink: str
    source_stmt: str
    sink_stmt: str


def module_dir_name(module: str) -> str:
    return module.replace("/", "_")


def read_text(path: Path) -> str:
    try:
        return path.read_text(errors="replace")
    except Exception:
        return ""


def words(text: str) -> set[str]:
    tokens = re.findall(r"[A-Za-z_][A-Za-z0-9_]{2,}", text.lower())
    return {t for t in tokens if t not in STOPWORDS and len(t) >= 3}


def base_no_ext(path: str) -> str:
    name = path.rsplit("/", 1)[-1]
    return re.sub(r"\.(c|h)$", "", name)


def extract_patch_files(patch: str) -> list[str]:
    files: set[str] = set()
    for m in re.finditer(r"^\+\+\+\s+b/(.+)$", patch, re.M):
        files.add(m.group(1).strip())
    for m in re.finditer(r"^diff --git a/(\S+) b/(\S+)", patch, re.M):
        files.add(m.group(2).strip())
    return sorted(files)


def extract_patch_functions(patch: str) -> list[str]:
    funcs: set[str] = set()
    for m in re.finditer(r"^@@.*@@\s*(.*)$", patch, re.M):
        tail = m.group(1).strip()
        # Common hunk tail: "static int foo(...)" or "foo(...)"
        fn = re.search(r"([A-Za-z_][A-Za-z0-9_]*)\s*\(", tail)
        if fn:
            funcs.add(fn.group(1))
    return sorted(funcs)


def extract_patch_old_ranges(patch: str) -> dict[str, list[tuple[int, int]]]:
    ranges: dict[str, list[tuple[int, int]]] = defaultdict(list)
    current_file = ""
    for line in patch.splitlines():
        m = re.match(r"^\+\+\+\s+b/(.+)$", line)
        if m:
            current_file = m.group(1).strip()
            continue
        m = re.match(r"^@@\s+-(\d+)(?:,(\d+))?\s+\+\d+(?:,\d+)?\s+@@", line)
        if m and current_file:
            start = int(m.group(1))
            count = int(m.group(2) or "1")
            ranges[current_file].append((start, start + max(count, 1) - 1))
    return {k: v for k, v in ranges.items()}


def extract_title_functions(title: str) -> list[str]:
    funcs: set[str] = set()
    m = re.search(r"\bin\s+(.+)$", title)
    if not m:
        return []
    tail = m.group(1)
    for part in re.split(r"\s*/\s*|,|\(|\)", tail):
        part = part.strip()
        if re.match(r"^[A-Za-z_][A-Za-z0-9_]*$", part):
            funcs.add(part)
    return sorted(funcs)


def extract_patch_subject(patch: str) -> str:
    for line in patch.splitlines()[:80]:
        if line.startswith("Subject:"):
            return line[len("Subject:"):].strip()
    return ""


def compact_report_excerpt(summary: str, patch: str, limit: int = 1400) -> str:
    chunks: list[str] = []
    title = re.search(r"^## Title\s*\n(.+)", summary, re.M)
    if title:
        chunks.append(f"Title: {title.group(1).strip()}")
    crash = re.search(r"\*\*Crash Type\*\*:\s*([^\n]+)", summary)
    if crash:
        chunks.append(f"Crash type: {crash.group(1).strip()}")
    subject = extract_patch_subject(patch)
    if subject:
        chunks.append(f"Patch subject: {subject}")

    # Most kernel commit messages sit between the Subject and the diffstat.
    msg_lines: list[str] = []
    in_msg = False
    for line in patch.splitlines():
        if line.startswith("Subject:"):
            in_msg = True
            continue
        if in_msg and line.startswith("---"):
            break
        if in_msg:
            stripped = line.strip()
            if stripped and not stripped.startswith(("Signed-off-by:", "Reported-by:", "Fixes:")):
                msg_lines.append(stripped)
    if msg_lines:
        chunks.append("Patch rationale: " + " ".join(msg_lines[:12]))

    text = "\n".join(chunks)
    return text[:limit]


def load_bug_info(bug_id: str, bug_dir: Path) -> BugInfo:
    root = bug_dir / bug_id
    summary = read_text(root / "summary.md")
    patch = read_text(root / "patch.diff")
    title = ""
    crash_type = ""

    m = re.search(r"^## Title\s*\n(.+)", summary, re.M)
    if m:
        title = m.group(1).strip()
    else:
        m = re.search(r"Title\s*[:：]\s*(.+)", summary)
        if m:
            title = m.group(1).strip()

    m = re.search(r"\*\*Crash Type\*\*:\s*([^\n]+)", summary)
    if m:
        crash_type = m.group(1).strip()

    patch_files = extract_patch_files(patch)
    patch_functions = extract_patch_functions(patch)
    patch_old_ranges = extract_patch_old_ranges(patch)
    title_functions = extract_title_functions(title)
    keyword_text = "\n".join([
        title,
        crash_type,
        " ".join(patch_files),
        " ".join(patch_functions),
        " ".join(title_functions),
    ])
    # Include selected diff identifiers, but keep it bounded.
    for line in patch.splitlines():
        if line.startswith(("+", "-")) and not line.startswith(("+++", "---")):
            keyword_text += "\n" + line[:160]

    return BugInfo(
        bug_id=bug_id,
        title=title,
        crash_type=crash_type,
        patch_files=patch_files,
        patch_functions=patch_functions,
        patch_old_ranges=patch_old_ranges,
        title_functions=title_functions,
        keywords=sorted(words(keyword_text))[:80],
        report_excerpt=compact_report_excerpt(summary, patch),
        patch_subject=extract_patch_subject(patch),
        has_report=bool(summary or patch),
    )


def extract_stmt_from_prompt(prompt: str, label: str) -> str:
    m = re.search(rf"{label} statement:\s*(.+)", prompt)
    return m.group(1).strip() if m else ""


def load_findings(report_path: Path) -> list[dict[str, Any]]:
    data = json.loads(read_text(report_path))
    findings = []
    for idx, item in enumerate(data.get("bugs", []), start=1):
        extra = item.get("extra", {})
        src = extra.get("source", {})
        sink = extra.get("sink", {})
        prompt = extra.get("candidate_summary", "")
        source_file = str(src.get("file", ""))
        sink_file = str(sink.get("file", ""))
        source_line = int(src.get("line") or 0)
        sink_line = int(sink.get("line") or 0)
        source_stmt = extract_stmt_from_prompt(prompt, "Source")
        sink_stmt = extract_stmt_from_prompt(prompt, "Sink")
        findings.append(
            {
                "id": idx,
                "pattern": item.get("pattern", ""),
                "predicate": item.get("predicate", ""),
                "source_file": source_file,
                "source_line": source_line,
                "sink_file": sink_file,
                "sink_line": sink_line,
                "source_stmt": source_stmt,
                "sink_stmt": sink_stmt,
                "text": "\n".join([
                    item.get("message", ""),
                    item.get("pattern", ""),
                    source_file,
                    sink_file,
                    source_stmt,
                    sink_stmt,
                    prompt[:1200],
                ]).lower(),
            }
        )
    return findings


def pattern_hint_words(pattern: str) -> set[str]:
    p = pattern.lower()
    hints: set[str] = set()
    for key, vals in PATTERN_HINTS.items():
        if key in p:
            hints.update(vals)
    return hints


def line_in_patch_range(bug: BugInfo, file_name: str, line: int) -> bool:
    if not line:
        return False
    finding_base = base_no_ext(file_name)
    for patch_file, ranges in bug.patch_old_ranges.items():
        if base_no_ext(patch_file) != finding_base:
            continue
        if any(start <= line <= end for start, end in ranges):
            return True
    return False


def score_candidate(bug: BugInfo, finding: dict[str, Any]) -> Candidate:
    score = 0
    detector_score = 0
    reasons: list[str] = []
    finding_files = {
        base_no_ext(finding["source_file"]),
        base_no_ext(finding["sink_file"]),
    }
    patch_file_bases = {base_no_ext(f) for f in bug.patch_files}
    if patch_file_bases and finding_files & patch_file_bases:
        score += 5
        reasons.append("patch-file")

    if (
        line_in_patch_range(bug, finding["source_file"], finding["source_line"])
        or line_in_patch_range(bug, finding["sink_file"], finding["sink_line"])
    ):
        score += 8
        reasons.append("patch-hunk-line")

    text = finding["text"]
    kw = set(bug.keywords)
    generic_kw = {"core", "net", "drivers", "sound", "linux", "struct", "static", "const", "int", "void"}
    matched_kw = sorted(k for k in kw if k not in generic_kw and k in text)
    if matched_kw:
        add = min(2, len(matched_kw))
        score += add
        reasons.append("keywords:" + ",".join(matched_kw[:6]))

    func_hits = [fn for fn in bug.patch_functions if fn and fn.lower() in text]
    if func_hits:
        score += 4
        reasons.append("functions:" + ",".join(func_hits[:4]))

    title_func_hits = [fn for fn in bug.title_functions if fn and fn.lower() in text]
    if title_func_hits:
        score += 6
        detector_score += 6
        reasons.append("title-functions:" + ",".join(title_func_hits[:4]))

    title_words = words(bug.title)
    title_hits = sorted(t for t in title_words if t not in generic_kw and t in text)
    if title_hits:
        add = min(2, len(title_hits))
        score += add
        detector_score += add
        reasons.append("title:" + ",".join(title_hits[:5]))

    hint_hits = pattern_hint_words(finding["pattern"]) & set(bug.keywords)
    if hint_hits:
        score += 1
        detector_score += 1
        reasons.append("pattern-hint:" + ",".join(sorted(hint_hits)[:5]))

    if not reasons and ("uaf" in finding["pattern"].lower() or "free" in finding["pattern"].lower()):
        if any(k in set(bug.keywords) for k in ("free", "kfree", "uaf", "release", "destroy")):
            score += 1
            detector_score += 1
            reasons.append("generic-lifecycle")

    return Candidate(
        finding_id=finding["id"],
        score=score,
        detector_score=detector_score,
        reasons=reasons,
        pattern=finding["pattern"],
        predicate=finding["predicate"],
        source=f'{finding["source_file"]}:{finding["source_line"]}',
        sink=f'{finding["sink_file"]}:{finding["sink_line"]}',
        source_stmt=finding["source_stmt"],
        sink_stmt=finding["sink_stmt"],
    )


def analyze(results_dir: Path, config_path: Path, bug_dir: Path, top_k: int) -> dict[str, Any]:
    config = json.loads(read_text(config_path))
    modules: dict[str, Any] = {}
    global_pattern_counts: Counter[str] = Counter()
    global_pattern_candidate_counts: Counter[str] = Counter()

    for module_cfg in config:
        module = module_cfg["module"]
        report_path = results_dir / module_dir_name(module) / "report.json"
        if not report_path.exists():
            continue
        findings = load_findings(report_path)
        for f in findings:
            global_pattern_counts[f["pattern"]] += 1

        bug_rows = []
        for bug_id in module_cfg.get("bug_ids", []):
            bug = load_bug_info(bug_id, bug_dir)
            scored = [score_candidate(bug, f) for f in findings]
            scored = [c for c in scored if c.score > 0]
            scored.sort(key=lambda c: (-c.score, c.finding_id))
            review_candidates = [c for c in scored if c.score >= 8]
            strong_candidates = [
                c for c in scored
                if c.score >= 10
                and ("patch-file" in c.reasons or "patch-hunk-line" in c.reasons)
                and any(
                    r.startswith(("functions:", "title-functions:", "title:", "pattern-hint:"))
                    or r == "patch-hunk-line"
                    for r in c.reasons
                )
            ]
            for c in scored[:top_k]:
                global_pattern_candidate_counts[c.pattern] += 1
            bug_rows.append(
                {
                    "bug": asdict(bug),
                    "candidate_count": len(scored),
                    "review_candidate_count": len(review_candidates),
                    "strong_candidate_count": len(strong_candidates),
                    "best_score": scored[0].score if scored else 0,
                    "best_strong": asdict(strong_candidates[0]) if strong_candidates else None,
                    "best": asdict(scored[0]) if scored else None,
                    "top_candidates": [asdict(c) for c in scored[:top_k]],
                }
            )

        modules[module] = {
            "findings": len(findings),
            "patterns": dict(Counter(f["pattern"] for f in findings)),
            "bugs": bug_rows,
        }

    return {
        "results_dir": str(results_dir),
        "config": str(config_path),
        "modules": modules,
        "pattern_counts": dict(global_pattern_counts),
        "pattern_candidate_counts": dict(global_pattern_candidate_counts),
    }


def write_markdown(data: dict[str, Any], out_path: Path) -> None:
    lines = [
        "# Recall Candidate Triage",
        "",
        f"Results: `{data['results_dir']}`",
        "",
        "This file is a triage aid, not an automatic TP oracle. `patch_free_score` is a weak semantic hint that does not use patch locations; `eval_score` may use ground-truth patch evidence and is only for benchmark review.",
        "",
        "## Module Summary",
        "",
        "| Module | Findings | Bugs | Bugs With Candidates | Best-Score Misses |",
        "| --- | ---: | ---: | ---: | --- |",
    ]
    for module, mod in data["modules"].items():
        bugs = mod["bugs"]
        with_candidates = sum(1 for b in bugs if b["candidate_count"] > 0)
        strong = sum(1 for b in bugs if b["strong_candidate_count"] > 0)
        misses = [b["bug"]["bug_id"] for b in bugs if b["strong_candidate_count"] == 0]
        lines.append(
            f"| `{module}` | {mod['findings']} | {len(bugs)} | {with_candidates} (strong {strong}) | "
            f"{', '.join(misses[:6])}{' ...' if len(misses) > 6 else ''} |"
        )

    lines += ["", "## Bug Candidates", ""]
    for module, mod in data["modules"].items():
        lines.append(f"### `{module}`")
        for row in mod["bugs"]:
            bug = row["bug"]
            title = bug["title"] or "(no title parsed)"
            lines.append("")
            lines.append(f"- `{bug['bug_id']}`: {title}")
            lines.append(f"  - patch files: {', '.join(bug['patch_files'][:6]) or 'unknown'}")
            if row["best"]:
                best = row["best"]
                lines.append(
                    f"  - best triage candidate: eval_score {best['score']}, "
                    f"patch_free_score {best['detector_score']} `{best['pattern']}` "
                    f"{best['source']} -> {best['sink']} ({'; '.join(best['reasons'])})"
                )
                if row["best_strong"]:
                    strong = row["best_strong"]
                    lines.append(
                        f"  - best strong: eval_score {strong['score']}, "
                        f"patch_free_score {strong['detector_score']} `{strong['pattern']}` "
                        f"{strong['source']} -> {strong['sink']} ({'; '.join(strong['reasons'])})"
                    )
                if best["source_stmt"] or best["sink_stmt"]:
                    lines.append(f"  - stmts: {best['source_stmt'][:120]} / {best['sink_stmt'][:120]}")
            else:
                lines.append("  - best candidate: none")

    lines += ["", "## Pattern Yield", ""]
    pattern_counts = Counter(data["pattern_counts"])
    candidate_counts = Counter(data["pattern_candidate_counts"])
    for pattern, count in pattern_counts.most_common():
        lines.append(f"- `{pattern}`: findings={count}, candidate_top_hits={candidate_counts.get(pattern, 0)}")

    out_path.write_text("\n".join(lines) + "\n")


def write_review_bundle(data: dict[str, Any], out_path: Path) -> None:
    lines = [
        "# Manual Recall Review Bundle",
        "",
        "Use this bundle to decide whether each expected bug is recalled by any ConGQL warning.",
        "",
        "Decision labels:",
        "- `hit`: the warning reports the same bug mechanism at the affected code or a clearly equivalent path.",
        "- `partial`: the warning is related but misses a key mechanism, object, ordering, or affected function.",
        "- `miss`: no listed warning plausibly detects the bug.",
        "",
        "Do not treat the triage scores as ground truth. They only help choose which warnings to read first.",
        "",
    ]

    for module, mod in data["modules"].items():
        lines.append(f"## `{module}`")
        for row in mod["bugs"]:
            bug = row["bug"]
            lines.extend([
                "",
                f"### `{bug['bug_id']}`",
                "",
                f"Title: {bug['title'] or '(unknown)'}",
                f"Crash type: {bug['crash_type'] or '(unknown)'}",
                f"Patch subject: {bug['patch_subject'] or '(unknown)'}",
                f"Patch files: {', '.join(bug['patch_files'][:8]) or '(unknown)'}",
            ])
            if bug.get("report_excerpt"):
                lines.extend(["", "Report excerpt:", "```text", bug["report_excerpt"], "```"])

            candidates = row.get("top_candidates", [])
            if not candidates:
                lines.extend(["", "Candidate warnings: none"])
                continue

            lines.extend(["", "Candidate warnings:"])
            for cand in candidates:
                lines.extend([
                    "",
                    f"- finding `{cand['finding_id']}` `{cand['pattern']}` / `{cand['predicate']}`",
                    f"  - eval_score: {cand['score']}; patch_free_score: {cand['detector_score']}",
                    f"  - source: {cand['source']}",
                    f"  - sink: {cand['sink']}",
                    f"  - triage reasons: {', '.join(cand['reasons']) or '(none)'}",
                ])
                if cand.get("source_stmt") or cand.get("sink_stmt"):
                    lines.extend([
                        "  - statements:",
                        "```text",
                        f"source: {cand.get('source_stmt', '')}",
                        f"sink:   {cand.get('sink_stmt', '')}",
                        "```",
                    ])
            lines.extend([
                "",
                "Reviewer decision: hit / partial / miss",
                "Reason:",
            ])

    out_path.write_text("\n".join(lines) + "\n")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--results-dir", required=True, type=Path)
    ap.add_argument("--config", default=DEFAULT_CONFIG, type=Path)
    ap.add_argument("--bug-dir", default=DEFAULT_BUG_DIR, type=Path)
    ap.add_argument("--output", required=True, type=Path)
    ap.add_argument("--top-k", default=5, type=int)
    args = ap.parse_args()

    data = analyze(args.results_dir, args.config, args.bug_dir, args.top_k)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
    md_path = args.output.with_suffix(".md")
    write_markdown(data, md_path)
    review_path = args.output.with_name(args.output.stem + ".review.md")
    write_review_bundle(data, review_path)
    print(f"Wrote {args.output}")
    print(f"Wrote {md_path}")
    print(f"Wrote {review_path}")


if __name__ == "__main__":
    main()
