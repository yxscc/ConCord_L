# ConGQL: Empirical Study Dataset and Static Concurrency Bug Detector

This repository contains the replication package for our paper:

> **Synchronization in Real-World Concurrency Bugs: An Empirical Study and Layered Static Detection**

It includes:
1. **Empirical Study Dataset (`empirical_study/`)**: Structured annotations, classification taxonomy codebook, summary dataset (`CSV` and `JSON`), and table reproduction scripts for **1,069 real-world concurrency bugs** across the **Linux kernel** (832 bugs), **MySQL Server** (163 bugs), and **Mozilla Firefox** (74 bugs) collected over a ten-year period (2016--2025).
2. **ConGQL Static Analyzer (`concord/` & `native/`)**: Source code of the **ConGQL** static concurrency bug detector, including the Clang/LLVM (v18.1.8) LibTooling base-graph ($\mathcal{G}_0$) extractor (`native/` in C++) and the Concurrent-Augmented Code Property Graph (**CACPG**) builder, `Topology` synthesizer, and `Pattern` query engine (`concord/` in Python).
3. **Unified DSL Specification Libraries (`specs/`)**: The three system-wide ConGQL specification libraries evaluated in the paper:
   - `specs/Linux/library.concord` (`LinuxUnified`: 21 `Topology` declarations, 7 `Pattern` queries, 146 statements / 261 LoC)
   - `specs/MySQL/library.concord` (`MySQLUnified`: 17 `Topology` declarations, 7 `Pattern` queries, 117 statements / 226 LoC)
   - `specs/Mozilla/library.concord` (`MozillaUnified`: 16 `Topology` declarations, 4 `Pattern` queries, 93 statements / 155 LoC)
4. **Evaluation Benchmark and Results (`evaluation/`)**: The 90-bug (180 paired pre-patch and post-patch versions) evaluation benchmark metadata (`benchmark_90_bugs.json`), deduplicated and verified detector outputs for **ConGQL** (`Full-T`, `Basic-T`, and `No-Sync`) and all four baselines (**UAFX**, **Infer RacerD**, **Infer Pulse**, and **Codex**), and the evaluation table reproduction script.

---

## Repository Structure

```text
.
├── README.md                          # Repository overview and reproduction guide
├── requirements.txt                   # Python dependencies
├── environment.yml                    # Conda environment specification
├── Makefile                           # Convenience commands for reproducing paper tables
├── empirical_study/                   # Section 3: Empirical Study (1,069 concurrency bugs)
│   ├── codebook.md                    # Taxonomy definitions and annotation criteria (RQ1-RQ3)
│   ├── dataset_1069.csv               # Flat summary table of all 1,069 bugs (CSV)
│   ├── dataset_1069.json              # Flat summary table of all 1,069 bugs (JSON)
│   ├── reproduce_study_tables.py      # Reproduces Tables 2, 3, 4, 5, and 6
│   └── annotations/                   # Source-grounded per-bug JSON annotations
│       ├── linux/                     # 832 Linux kernel concurrency bugs (SYZBOT-*)
│       ├── mysql/                     # 163 MySQL Server concurrency bugs (MYSQL-GH-*)
│       └── firefox/                   # 74 Mozilla Firefox concurrency bugs (MOZILLA-*)
├── specs/                             # Section 4 & 5.1: Unified ConGQL DSL Libraries
│   ├── Linux/library.concord          # LinuxUnified (21 Topology + 7 Pattern, 261 LoC)
│   ├── MySQL/library.concord          # MySQLUnified (17 Topology + 7 Pattern, 226 LoC)
│   └── Mozilla/library.concord        # MozillaUnified (16 Topology + 4 Pattern, 155 LoC)
├── concord/                           # Section 4 & 5.1: ConGQL Python Engine
│   └── protocol/                      # DSL parser, CACPG builder, Topology & Pattern engine
├── native/                            # Section 4 & 5.1: Clang/LLVM C++ Base Graph Extractor
│   ├── CMakeLists.txt                 # CMake build configuration for concord- graphing tool
│   └── extractor/                     # Clang LibTooling AST/CFG/value-flow extractor
└── evaluation/                        # Section 5: Experimental Evaluation (RQ4-RQ6)
    ├── benchmark_90_bugs.json         # 90 benchmark cases (180 pre/post-patch versions)
    ├── reproduce_eval_tables.py       # Reproduces Section 5.1 stats and Tables 8, 9, and 10
    └── results/
        ├── concord_evaluated_reports.json   # Evaluated reports for Full-T, Basic-T, No-Sync
        └── baseline_evaluated_reports.json  # Evaluated reports for UAFX, RacerD, Pulse, Codex
```

---

## Quick Start: Reproducing All Paper Tables

Reproducing the empirical study tables (**Tables 2--6**) and evaluation tables (**Section 5.1** and **Tables 8--10**) requires only Python 3.9+ (standard library only; no external packages required).

### 1. Reproduce Empirical Study Tables (Section 3: Tables 2, 3, 4, 5, and 6)

```bash
python empirical_study/reproduce_study_tables.py
```

This script reads `empirical_study/dataset_1069.json` and outputs:
- **Table 2**: Overview of studied systems and dataset filtering stages (2016--2025).
- **Table 3 (RQ1)**: Distribution of primary synchronization mechanisms, implementation forms (`Standard API` vs. `Ad-Hoc Variable`), and multi-mechanism coexistence (`Pre-fix` and `Post-fix`).
- **Table 4 (RQ2)**: Cross-tabulation of concurrency bug patterns (`Order Violation`, `Atomicity Violation`, `Data Race`, `Deadlock`, `Other`) across the ten primary synchronization mechanisms.
- **Table 5 (RQ2)**: Mapping from the ten synchronization mechanism categories to the four source-level synchronization forms (`Ordering`, `Protection`, `Guard`, `Atomicity`).
- **Table 6 (RQ3)**: Distribution of concrete repair actions, paradigm shifts, and modification scopes (`Single Function` vs. `Multi-Function / File`).

### 2. Reproduce Evaluation Tables (Section 5: Section 5.1, Table 8, Table 9, and Table 10)

```bash
python evaluation/reproduce_eval_tables.py
```

This script parses the unified DSL libraries in `specs/*/library.concord` using `concord.protocol.dsl.Parser` and analyzes the evaluated results in `evaluation/` to output:
- **Section 5.1 Summary**: Exact `Topology` declaration counts, `Pattern` query counts, statement counts, and LoC for `LinuxUnified`, `MySQLUnified`, and `MozillaUnified`.
- **Table 8 (RQ4)**: Effectiveness comparison (`Recall`, `Reports`, `Precision`) between **ConGQL** and **UAFX** (35 Linux concurrency UAFs), **Infer RacerD** (19 C++ data races), **Infer Pulse** (42 C/C++ memory-lifetime bugs), and **Codex** (all 90 benchmark bugs).
- **Table 9 (RQ5)**: Ablation study of synchronization modeling (`Full-T`, `Basic-T`, and `No-Sync`) across all 90 paired pre-patch and post-patch cases (180 versions).
- **Table 10 (RQ6)**: Code scale (`Cases`, `TUs`, `LoC`) and checking time (`Median`, `Mean`, `Total`) across the 90 pre-patch cases and 180 paired versions.

---

## Building and Running the ConGQL Analyzer on Source Translation Units

### Prerequisites
- **Python**: 3.9+
- **LLVM / Clang LibTooling**: 18.1.8 (for building the C++ base-graph extractor in `native/`)
- **CMake**: 3.20+ and a C++17 compiler

### 1. Build the C++ Base-Graph ($\mathcal{G}_0$) Extractor

```bash
cmake -S native -B native/build -DCMAKE_BUILD_TYPE=Release
cmake --build native/build -j
```

### 2. Run ConGQL on Extracted Translation-Unit Graphs

```bash
python -m concord.protocol \
  --spec specs/Linux/library.concord \
  --graph-dir <path-to-extracted-G0-graphs> \
  --mode Full-T \
  --output report.json
```

Supported synchronization ablation modes (`--mode`) correspond directly to Section 5.5 (RQ5):
- `Full-T` (default): Enables all `Topology` declarations (both standard OS/language primitives and domain-specific synchronization APIs/guards).
- `Basic-T`: Retains `Fork` rules and standard OS/language lock, join, and completion primitives while disabling framework- and project-specific synchronization declarations.
- `No-Sync`: Retains `Fork` dispatch rules while disabling all synchronization ordering, protection, guard, and atomicity declarations.
