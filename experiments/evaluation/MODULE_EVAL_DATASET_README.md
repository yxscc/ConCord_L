# Module Evaluation Dataset

Generated: 2026-03-17 16:53

## Overview

This dataset contains 3 Linux kernel modules selected for ConCord evaluation.
Each module contains multiple bugs that can be detected in a single version, reducing version switching overhead.

## Modules

| Module | Version | Bug Count | Types |
|--------|---------|-----------|-------|
| `fs/btrfs` | 0697d9a61099 | 15 | Deadlock:7, UAF:6, SleepInAtomic:1, Warning:1 |
| `drivers/usb` | fc05481b2fca | 25 | UAF:20, Deadlock:4, SleepInAtomic:1 |
| `sound/core` | e1a7bfe38079 | 27 | UAF:12, DataRace:8, Deadlock:5, SleepInAtomic:2 |

## Total Statistics

- **Modules**: 3
- **Total Bugs**: 67
- **Average Bugs per Scan**: 22.3

## Usage

```bash
# For each module:
cd /path/to/linux
git checkout <pivot_commit>^  # checkout to version before first fix

# Run ConCord
concord analyze --module <module_path>
```

## Files

- `module_eval_dataset.json` - Full dataset with bug details
- `module_eval_commands.json` - Simplified config for automation
- `filtered_modules.json` - Intermediate filtered results
- `candidate_modules.json` - Initial candidate analysis
