#!/usr/bin/env python3
"""
基于 MODULE_DATASET_SELECTION.md 推荐的新数据集进行评估
包含 3 个模块：sound/core, fs/btrfs, drivers/usb
"""

import os
import sys
import subprocess
import json
from pathlib import Path
from datetime import datetime

PROJECT_ROOT = Path("/home/ConCord")
LINUX_GIT = PROJECT_ROOT / "targets" / "linux.git"
SPECS_DIR = PROJECT_ROOT / "experiments" / "recall" / "linux_kernel" / "specs"

# 新数据集配置
NEW_DATASET = {
    "sound/core": {
        "version": "e1a7bfe38079^",
        "target_path": "sound/core",
        "bug_count": 27,
        "loc": 45099,
        "types": {"UAF": 12, "DataRace": 8, "Deadlock": 5, "SleepInAtomic": 2},
    },
    "fs/btrfs": {
        "version": "0697d9a61099^",
        "target_path": "fs/btrfs",
        "bug_count": 15,
        "loc": 138556,
        "types": {"Deadlock": 7, "UAF": 6, "SleepInAtomic": 1, "Warning": 1},
    },
    "drivers/usb": {
        "version": "fc05481b2fca^",
        "target_path": "drivers/usb",
        "bug_count": 25,
        "loc": 517377,
        "types": {"UAF": 20, "Deadlock": 4, "SleepInAtomic": 1},
    },
}

# 通用 specs（适用于所有模块）
COMMON_SPECS = [
    SPECS_DIR / "linux_kernel_topology.concord",
    SPECS_DIR / "q6_lock_order_violation.concord",
    SPECS_DIR / "q2_timer_remove_uaf.concord",
    SPECS_DIR / "q3_workqueue_lifecycle_uaf.concord",
]


def run_module_eval(module_name: str, config: dict, output_base: Path):
    """评估单个模块"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    module_safe = module_name.replace("/", "_")
    output_dir = output_base / f"{module_safe}_{timestamp}"
    output_dir.mkdir(parents=True, exist_ok=True)
    
    log_file = output_dir / "output.log"
    
    print(f"\n{'='*60}")
    print(f"Module: {module_name}")
    print(f"Version: {config['version']}")
    print(f"LOC: {config['loc']:,}")
    print(f"Expected bugs: {config['bug_count']}")
    print(f"Types: {config['types']}")
    print(f"Output: {output_dir}")
    print(f"{'='*60}\n")
    
    # Checkout version
    print(f"Checking out {config['version']}...")
    subprocess.run(['git', 'stash'], cwd=LINUX_GIT, capture_output=True)
    result = subprocess.run(
        ['git', 'checkout', config['version']], 
        cwd=LINUX_GIT, capture_output=True, text=True
    )
    if result.returncode != 0:
        print(f"Checkout failed: {result.stderr}")
        return None
    
    # Build command
    target_path = LINUX_GIT / config['target_path']
    cmd = [
        sys.executable,
        str(PROJECT_ROOT / "concord" / "main.py"),
        "-t", str(target_path),
    ]
    for spec in COMMON_SPECS:
        if spec.exists():
            cmd += ["--spec", str(spec)]
    
    env = os.environ.copy()
    env["LLM_EVAL"] = "0"
    env["PYTHONUNBUFFERED"] = "1"
    env["CONCORD_OUTPUT_DIR"] = str(output_dir)
    
    print(f"Running ConCord with {len(COMMON_SPECS)} specs...")
    print(f"Command: {' '.join(cmd[:6])}...")
    
    start_time = datetime.now()
    
    with open(log_file, "w") as f:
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
            print(line, end='', flush=True)
            f.write(line)
        
        proc.wait()
    
    elapsed = datetime.now() - start_time
    
    print(f"\n{'='*60}")
    print(f"Module {module_name} complete")
    print(f"Exit code: {proc.returncode}")
    print(f"Elapsed: {elapsed}")
    print(f"Results: {output_dir}")
    print(f"{'='*60}\n")
    
    return {
        "module": module_name,
        "exit_code": proc.returncode,
        "elapsed_seconds": elapsed.total_seconds(),
        "output_dir": str(output_dir),
    }


def main():
    import argparse
    parser = argparse.ArgumentParser(description="Run evaluation on new dataset")
    parser.add_argument("--modules", nargs="+", 
                       choices=list(NEW_DATASET.keys()) + ["all"],
                       default=["sound/core"],
                       help="Modules to evaluate (default: sound/core)")
    parser.add_argument("--list", action="store_true", help="List available modules")
    args = parser.parse_args()
    
    if args.list:
        print("\nAvailable modules in new dataset:\n")
        print(f"{'Module':<15} {'Version':<20} {'LOC':>10} {'Bugs':>6} {'Types'}")
        print("-" * 80)
        for name, cfg in NEW_DATASET.items():
            types_str = ", ".join(f"{k}:{v}" for k, v in cfg['types'].items())
            print(f"{name:<15} {cfg['version']:<20} {cfg['loc']:>10,} {cfg['bug_count']:>6} {types_str}")
        return
    
    modules = list(NEW_DATASET.keys()) if "all" in args.modules else args.modules
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_base = PROJECT_ROOT / "experiments" / "evaluation" / "results" / f"new_dataset_{timestamp}"
    output_base.mkdir(parents=True, exist_ok=True)
    
    results = []
    for module in modules:
        if module not in NEW_DATASET:
            print(f"Unknown module: {module}")
            continue
        result = run_module_eval(module, NEW_DATASET[module], output_base)
        if result:
            results.append(result)
    
    # Save summary
    summary_file = output_base / "summary.json"
    with open(summary_file, "w") as f:
        json.dump({
            "timestamp": timestamp,
            "modules_evaluated": len(results),
            "results": results,
        }, f, indent=2)
    
    print(f"\n{'='*60}")
    print(f"All evaluations complete")
    print(f"Summary: {summary_file}")
    print(f"{'='*60}")
    
    # Restore git
    subprocess.run(['git', 'checkout', 'master'], cwd=LINUX_GIT, capture_output=True)


if __name__ == "__main__":
    main()
