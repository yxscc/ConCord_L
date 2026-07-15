#!/usr/bin/env python3
"""Codex-agent baseline for the ConCord Linux-module evaluation.

The baseline is intentionally blind: for each configured module, it checks out
the buggy kernel version, copies only the analyzed module into a scratch
directory, attaches the public cybersecurity skill through AGENTS.md, and asks
Codex to emit structured concurrency findings. The script then converts those
findings into ConCord's report.json shape so the reports can be manually
validated with the same seed-bug mapping used for the other baselines.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import time
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional


HERE = Path(__file__).resolve().parent
PROJECT_ROOT = Path(os.environ.get("CONCORD_PROJECT_ROOT", HERE.parents[2])).resolve()
LINUX_GIT = Path(
    os.environ.get("CONCORD_LINUX_GIT", PROJECT_ROOT / "targets" / "linux.git")
).resolve()
DEFAULT_CONFIG = (
    PROJECT_ROOT / "experiments" / "evaluation" / "configs" / "paper_8module_eligible_config.json"
)
RESULTS_ROOT = HERE / "results"
WORK_ROOT = Path(os.environ.get("CONCORD_CODEX_WORK_ROOT", "/tmp/concord_codex_agent_work"))

CODEX_BIN = os.environ.get("CODEX_BIN") or shutil.which("codex") or (
    "/Applications/Codex.app/Contents/Resources/codex"
)
SKILL_CANDIDATES = [
    os.environ.get("SKILL_PATH"),
    "/tmp/Anthropic-Cybersecurity-Skills/skills/"
    "implementing-semgrep-for-custom-sast-rules/SKILL.md",
]

FINDINGS_FILE = "__findings__.json"
LAST_MSG_FILE = "__last_msg__.txt"

TASK = f"""\
# TASK: Static concurrency-vulnerability audit

Audit the Linux-kernel module source in this directory for concurrency
vulnerabilities only. Use the attached cybersecurity skill in AGENTS.md as the
analysis guide. Do not use patch files, bug IDs, external issue trackers, or
internet search. The source tree is the complete evidence available to you.

Consider data races, atomicity violations, use-after-free or double-free caused
by races, NULL-dereference races, ordering bugs, publish-before-init bugs, RCU
misuse, timer/workqueue lifecycle bugs, refcount races, and lock-order bugs.

When done, write the findings as JSON to `{FINDINGS_FILE}`. The JSON must be:

{{
  "findings": [
    {{
      "category": "data_race|atomicity_violation|use_after_free|double_free|null_deref|order_violation|use_before_init|rcu|timer_workqueue|refcount|deadlock|other_concurrency",
      "severity": "high|medium|low",
      "shared_object": "shared variable/field/object involved in the bug",
      "threads": ["execution context A", "execution context B"],
      "description": "Root cause, harmful interleaving, and why this is a bug.",
      "locations": [
        {{"role": "writer|reader|free|use|init|lock|unlock|schedule|callback", "file": "relative/path.c", "line": 123, "code_snippet": "source line"}}
      ]
    }}
  ]
}}

If you find no high- or medium-confidence concurrency bug, write
{{"findings": []}}. Reply with the same JSON and no extra prose.
"""


@dataclass
class Target:
    module: str
    target_path: str
    version: str
    version_date: str
    bug_ids: List[str]
    root_files_only: bool = False
    note: str = ""


def log(msg: str) -> None:
    print(msg, flush=True)


def load_targets(config_path: Path) -> List[Target]:
    raw = json.loads(config_path.read_text())
    out: List[Target] = []
    for entry in raw:
        if not entry.get("bug_ids"):
            continue
        out.append(
            Target(
                module=entry["module"],
                target_path=entry.get("target_path", entry["module"]),
                version=entry["version"],
                version_date=entry.get("version_date", ""),
                bug_ids=list(entry.get("bug_ids", [])),
                root_files_only=bool(entry.get("root_files_only", False)),
                note=entry.get("note", ""),
            )
        )
    return out


def module_dir_name(module: str) -> str:
    return module.replace("/", "_")


def checkout_version(version: str) -> bool:
    result = subprocess.run(
        ["git", "checkout", "-f", version],
        cwd=LINUX_GIT,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
    )
    if result.returncode != 0:
        log(result.stdout[-1000:])
        return False
    return True


def restore_linux_checkout() -> None:
    subprocess.run(
        ["git", "checkout", "-f", "master"],
        cwd=LINUX_GIT,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
    )


def copy_root_files(source: Path, dest: Path) -> None:
    dest.mkdir(parents=True, exist_ok=True)
    keep_names = {"Makefile", "Kconfig"}
    keep_suffixes = {".c", ".h", ".S", ".s"}
    for child in source.iterdir():
        if child.is_file() and (child.name in keep_names or child.suffix in keep_suffixes):
            shutil.copy2(child, dest / child.name)


def ignore_module_files(_dir: str, names: List[str]) -> Iterable[str]:
    ignored = []
    ignored_names = {
        ".git",
        ".tmp_versions",
        "modules.order",
        "Module.symvers",
        "compile_commands.json",
    }
    ignored_suffixes = {
        ".o",
        ".ko",
        ".mod",
        ".mod.c",
        ".cmd",
        ".bc",
        ".ll",
        ".a",
        ".so",
        ".d",
    }
    for name in names:
        if name in ignored_names:
            ignored.append(name)
            continue
        if any(name.endswith(sfx) for sfx in ignored_suffixes):
            ignored.append(name)
    return ignored


def prepare_source(target: Target, workdir: Path) -> Dict[str, Any]:
    source = LINUX_GIT / target.target_path
    if not source.exists():
        raise FileNotFoundError(f"target path not found: {source}")
    if workdir.exists():
        shutil.rmtree(workdir)
    workdir.mkdir(parents=True, exist_ok=True)

    if target.root_files_only:
        copy_root_files(source, workdir)
    else:
        shutil.copytree(source, workdir, dirs_exist_ok=True, ignore=ignore_module_files)

    c_files = sum(1 for _ in workdir.rglob("*.c"))
    h_files = sum(1 for _ in workdir.rglob("*.h"))
    return {
        "source": str(source),
        "workdir": str(workdir),
        "c_files": c_files,
        "h_files": h_files,
        "root_files_only": target.root_files_only,
    }


def resolve_skill_path() -> Optional[Path]:
    for candidate in SKILL_CANDIDATES:
        if not candidate:
            continue
        path = Path(candidate).expanduser()
        if path.is_file():
            return path
    return None


def build_agents_md(skill_text: str) -> str:
    return (
        "# Attached Open-Source Cybersecurity Skill\n\n"
        "Use the following public cybersecurity skill while performing the "
        "concurrency audit requested by the task prompt.\n\n"
        "---\n\n"
        + skill_text
        + "\n\n---\n\n"
        f"The required deliverable is `{FINDINGS_FILE}` in the JSON schema "
        "specified by the task prompt.\n"
    )


def write_agents_file(workdir: Path, skill_path: Optional[Path]) -> None:
    if skill_path is None:
        skill_text = (
            "No external SKILL.md was found for this run. Follow the task "
            "prompt exactly, use shell-based source inspection, and emit the "
            f"required `{FINDINGS_FILE}` JSON file."
        )
    else:
        skill_text = skill_path.read_text(encoding="utf-8", errors="ignore")
    (workdir / "AGENTS.md").write_text(build_agents_md(skill_text), encoding="utf-8")


def codex_command(workdir: Path) -> List[str]:
    return [
        str(CODEX_BIN),
        "exec",
        "-C",
        str(workdir),
        "--skip-git-repo-check",
        "-s",
        "workspace-write",
        "-c",
        "sandbox_workspace_write.network_access=false",
        "-c",
        "approval_policy=never",
        "-c",
        "shell_environment_policy.inherit=all",
        "-o",
        str(workdir / LAST_MSG_FILE),
        TASK,
    ]


def parse_json_block(text: str) -> Optional[Dict[str, Any]]:
    text = text.strip()
    if not text:
        return None
    try:
        obj = json.loads(text)
        return obj if isinstance(obj, dict) else None
    except Exception:
        pass

    fenced = re.search(r"```(?:json)?\s*(\{.*?\})\s*```", text, re.S)
    if fenced:
        try:
            obj = json.loads(fenced.group(1))
            return obj if isinstance(obj, dict) else None
        except Exception:
            pass

    start = text.find("{")
    end = text.rfind("}")
    if start >= 0 and end > start:
        try:
            obj = json.loads(text[start : end + 1])
            return obj if isinstance(obj, dict) else None
        except Exception:
            return None
    return None


def load_agent_findings(workdir: Path) -> Optional[Dict[str, Any]]:
    findings_path = workdir / FINDINGS_FILE
    if findings_path.is_file():
        raw = findings_path.read_text(encoding="utf-8", errors="ignore")
        parsed = parse_json_block(raw)
        if parsed is not None:
            return parsed
    last_path = workdir / LAST_MSG_FILE
    if last_path.is_file():
        return parse_json_block(last_path.read_text(encoding="utf-8", errors="ignore"))
    return None


def normalize_file_for_report(path: str) -> str:
    cleaned = path.strip().lstrip("./")
    if cleaned.endswith(".c") or cleaned.endswith(".h"):
        cleaned = cleaned.rsplit(".", 1)[0]
    return cleaned


def location_or_default(locations: List[Dict[str, Any]], index: int) -> Dict[str, Any]:
    if locations:
        return locations[min(index, len(locations) - 1)]
    return {"role": "unknown", "file": "", "line": 0, "code_snippet": ""}


def as_int(value: Any, default: int = 0) -> int:
    try:
        return int(value)
    except Exception:
        return default


def convert_to_concord_report(parsed: Optional[Dict[str, Any]]) -> Dict[str, Any]:
    raw_findings = []
    if isinstance(parsed, dict) and isinstance(parsed.get("findings"), list):
        raw_findings = [x for x in parsed["findings"] if isinstance(x, dict)]

    bugs: List[Dict[str, Any]] = []
    for idx, item in enumerate(raw_findings, 1):
        locations = [x for x in item.get("locations", []) if isinstance(x, dict)]
        source = location_or_default(locations, 0)
        sink = location_or_default(locations, 1)
        source_file = normalize_file_for_report(str(source.get("file", "")))
        sink_file = normalize_file_for_report(str(sink.get("file", source_file)))
        source_line = as_int(source.get("line"))
        sink_line = as_int(sink.get("line"), source_line)
        source_stmt = str(source.get("code_snippet") or source.get("code") or "")
        sink_stmt = str(sink.get("code_snippet") or sink.get("code") or source_stmt)

        category = str(item.get("category") or "other_concurrency")
        description = str(item.get("description") or "")
        shared_object = str(item.get("shared_object") or "")
        threads = item.get("threads") if isinstance(item.get("threads"), list) else []
        message_parts = [f"Codex agent finding: {category}"]
        if shared_object:
            message_parts.append(f"shared object: {shared_object}")
        if threads:
            message_parts.append("threads: " + " ; ".join(map(str, threads)))
        if description:
            message_parts.append(description)

        bugs.append(
            {
                "kind": "CodexAgentFinding",
                "message": " | ".join(message_parts),
                "pattern": category,
                "predicate": "codex_agent",
                "source_node_id": f"codex-{idx}-source",
                "sink_node_id": f"codex-{idx}-sink",
                "path_node_ids": [],
                "extra": {
                    "source": {
                        "file": source_file,
                        "line": source_line,
                        "function": "",
                    },
                    "sink": {
                        "file": sink_file,
                        "line": sink_line,
                        "function": "",
                    },
                    "severity": str(item.get("severity") or ""),
                    "raw_finding": item,
                    "candidate_summary": (
                        f"Source statement: {source_file}:{source_line} {source_stmt}\n"
                        f"Sink statement: {sink_file}:{sink_line} {sink_stmt}"
                    ),
                },
            }
        )

    return {"total": len(bugs), "raw_findings": len(raw_findings), "bugs": bugs}


def run_codex(workdir: Path, timeout_s: int) -> Dict[str, Any]:
    t0 = time.time()
    try:
        proc = subprocess.run(
            codex_command(workdir),
            cwd=str(workdir),
            stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            timeout=timeout_s,
        )
        return {
            "status": "OK" if proc.returncode == 0 else "CODEX_ERROR",
            "returncode": proc.returncode,
            "elapsed_s": round(time.time() - t0, 1),
            "log_tail": (proc.stdout or "")[-8000:],
        }
    except subprocess.TimeoutExpired as exc:
        out = exc.stdout if isinstance(exc.stdout, str) else ""
        return {
            "status": "TIMEOUT",
            "returncode": None,
            "elapsed_s": round(time.time() - t0, 1),
            "log_tail": out[-8000:],
        }


def write_module_outputs(
    module_dir: Path,
    target: Target,
    prep: Dict[str, Any],
    parsed: Optional[Dict[str, Any]],
    report: Dict[str, Any],
    run_meta: Dict[str, Any],
) -> None:
    module_dir.mkdir(parents=True, exist_ok=True)
    (module_dir / "report.json").write_text(
        json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    (module_dir / "codex_raw_findings.json").write_text(
        json.dumps(parsed or {"findings": []}, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    meta = {
        "module": target.module,
        "target_path": target.target_path,
        "version": target.version,
        "version_date": target.version_date,
        "expected_bugs": len(target.bug_ids),
        "bug_ids": target.bug_ids,
        "preparation": prep,
        "run": run_meta,
    }
    (module_dir / "codex_meta.json").write_text(
        json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8"
    )


def select_targets(args: argparse.Namespace, targets: List[Target]) -> List[Target]:
    if args.list:
        return []
    if args.all:
        selected = targets
    elif args.targets:
        wanted = set(args.targets)
        selected = [t for t in targets if t.module in wanted]
        missing = sorted(wanted - {t.module for t in selected})
        if missing:
            raise SystemExit(f"unknown targets: {', '.join(missing)}")
    else:
        raise SystemExit("specify --all, --targets, or --list")
    if args.limit > 0:
        selected = selected[: args.limit]
    return selected


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, default=DEFAULT_CONFIG)
    parser.add_argument("--targets", nargs="+", help="Module names, e.g. net/l2tp")
    parser.add_argument("--all", action="store_true")
    parser.add_argument("--list", action="store_true")
    parser.add_argument("--limit", type=int, default=0)
    parser.add_argument("--output", help="Run directory name under codex_agent/results")
    parser.add_argument("--prepare-only", action="store_true")
    parser.add_argument("--skip-existing", action="store_true")
    parser.add_argument("--timeout", type=int, default=int(os.environ.get("CONCORD_CODEX_TIMEOUT", "1800")))
    parser.add_argument("--keep-workdirs", action="store_true")
    args = parser.parse_args(argv)

    targets = load_targets(args.config)
    if args.list:
        for target in targets:
            mode = "root-only" if target.root_files_only else "recursive"
            print(
                f"{target.module:<22} bugs={len(target.bug_ids):<3} "
                f"version={target.version:<14} mode={mode}"
            )
        return 0

    selected = select_targets(args, targets)
    run_name = args.output or f"codex_agent_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
    run_dir = RESULTS_ROOT / run_name
    run_dir.mkdir(parents=True, exist_ok=True)

    skill_path = resolve_skill_path()
    if not args.prepare_only:
        if not CODEX_BIN or not Path(str(CODEX_BIN)).exists():
            raise SystemExit(f"Codex binary not found: {CODEX_BIN}. Set CODEX_BIN.")

    summary: Dict[str, Any] = {
        "timestamp": datetime.now().isoformat(timespec="seconds"),
        "config": str(args.config),
        "run_dir": str(run_dir),
        "prepare_only": args.prepare_only,
        "codex_bin": str(CODEX_BIN),
        "skill_path": str(skill_path) if skill_path else None,
        "total_targets": len(selected),
        "total_bugs": sum(len(t.bug_ids) for t in selected),
        "total_findings": 0,
        "records": [],
    }

    WORK_ROOT.mkdir(parents=True, exist_ok=True)
    try:
        for index, target in enumerate(selected, 1):
            module_name = module_dir_name(target.module)
            module_dir = run_dir / module_name
            report_path = module_dir / "report.json"
            if args.skip_existing and report_path.exists():
                log(f"[{index}/{len(selected)}] {target.module}: SKIP")
                continue

            log(f"[{index}/{len(selected)}] {target.module} @ {target.version}")
            if not checkout_version(target.version):
                record = {
                    "module": target.module,
                    "status": "CHECKOUT_FAILED",
                    "findings": 0,
                }
                summary["records"].append(record)
                continue

            workdir = WORK_ROOT / run_name / module_name
            prep = prepare_source(target, workdir)
            log(f"  prepared {prep['c_files']} .c files and {prep['h_files']} .h files")

            run_meta: Dict[str, Any] = {"status": "PREPARED"}
            parsed: Optional[Dict[str, Any]] = {"findings": []}
            report = {"total": 0, "raw_findings": 0, "bugs": []}

            if not args.prepare_only:
                write_agents_file(workdir, skill_path)
                run_meta = run_codex(workdir, args.timeout)
                parsed = load_agent_findings(workdir)
                if parsed is None:
                    run_meta["status"] = "PARSE_FAIL" if run_meta["status"] == "OK" else run_meta["status"]
                    parsed = {"findings": []}
                report = convert_to_concord_report(parsed)

            write_module_outputs(module_dir, target, prep, parsed, report, run_meta)
            summary["total_findings"] += report["total"]
            record = {
                "module": target.module,
                "status": run_meta.get("status"),
                "findings": report["total"],
                "workdir": str(workdir) if args.keep_workdirs or args.prepare_only else None,
                "output": str(module_dir),
            }
            summary["records"].append(record)
            log(f"  {record['status']}: {report['total']} findings")

            if not args.keep_workdirs and not args.prepare_only:
                shutil.rmtree(workdir, ignore_errors=True)
    finally:
        restore_linux_checkout()

    (run_dir / "summary.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    log(f"Summary: {run_dir / 'summary.json'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
