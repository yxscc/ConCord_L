#!/usr/bin/env python3
"""
针对 fs/btrfs 只运行相关 patterns 的评估脚本
跳过 RCUListTraversalRace 等无关且耗时的 patterns
"""

import os
import sys
import subprocess
from pathlib import Path
from datetime import datetime

PROJECT_ROOT = Path("/home/ConCord")
LINUX_GIT = PROJECT_ROOT / "targets" / "linux.git"
SPECS_DIR = PROJECT_ROOT / "experiments" / "recall" / "linux_kernel" / "specs"

# btrfs bugs:
# - 3 Deadlock: q6_lock_order_violation.concord
# - 4 UAF: q2_timer_remove_uaf.concord, q3_workqueue_lifecycle_uaf.concord, q17_async_free_uaf.concord

TARGETED_SPECS = [
    SPECS_DIR / "linux_kernel_topology.concord",  # topology 必须
    SPECS_DIR / "q6_lock_order_violation.concord",  # Deadlock patterns
    SPECS_DIR / "q2_timer_remove_uaf.concord",      # Timer UAF
    SPECS_DIR / "q3_workqueue_lifecycle_uaf.concord",  # Workqueue UAF
    SPECS_DIR / "q17_async_free_uaf.concord",       # Async free UAF
    SPECS_DIR / "q21_object_lifecycle_uaf.concord", # General object lifecycle
]

# btrfs config
BTRFS_VERSION = "fde212e44f45"
BTRFS_TARGET = LINUX_GIT / "fs" / "btrfs"

def main():
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_dir = PROJECT_ROOT / "experiments" / "evaluation" / "results" / f"btrfs_targeted_{timestamp}"
    output_dir.mkdir(parents=True, exist_ok=True)
    
    log_file = output_dir / "output.log"
    
    print(f"=== Targeted btrfs evaluation ===")
    print(f"Version: {BTRFS_VERSION}")
    print(f"Specs: {len(TARGETED_SPECS)}")
    print(f"Output: {output_dir}")
    
    # Checkout version
    print(f"\nChecking out {BTRFS_VERSION}...")
    subprocess.run(['git', 'stash'], cwd=LINUX_GIT, capture_output=True)
    result = subprocess.run(['git', 'checkout', BTRFS_VERSION], cwd=LINUX_GIT, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"Checkout failed: {result.stderr}")
        return
    
    # Build command
    cmd = [
        sys.executable,
        str(PROJECT_ROOT / "concord" / "main.py"),
        "-t", str(BTRFS_TARGET),
    ]
    for spec in TARGETED_SPECS:
        if spec.exists():
            cmd += ["--spec", str(spec)]
    
    env = os.environ.copy()
    env["LLM_EVAL"] = "0"
    env["PYTHONUNBUFFERED"] = "1"
    env["CONCORD_OUTPUT_DIR"] = str(output_dir)
    
    print(f"\nRunning ConCord with {len(TARGETED_SPECS)} targeted specs...")
    print(f"Command: {' '.join(cmd[:6])}...")
    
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
    
    print(f"\n=== Evaluation complete ===")
    print(f"Exit code: {proc.returncode}")
    print(f"Results: {output_dir}")
    
    # Restore git
    subprocess.run(['git', 'checkout', 'master'], cwd=LINUX_GIT, capture_output=True)

if __name__ == "__main__":
    main()
