# Baselines Experiment Progress

> Last updated: 2026-03-24

## Overview

本实验使用两个传统静态分析工具（SVF、UAFX）作为 baseline，对 ConCord 评估数据集中的 8 个 Linux 内核模块进行并发 bug 检测，并通过 LLM recall 分析与 ConCord 的结果做对比。

### Target Modules

| Module | Kernel Path | Version (buggy) | LOC |
|--------|-------------|-----------------|-----|
| net_l2tp | net/l2tp | `6b9f34239b00^` | 7K |
| net_xfrm | net/xfrm | `12750abad517^` | 17K |
| net_sctp | net/sctp | `1d88ba1ebb27^` | 43K |
| drivers_usb_misc | drivers/usb/misc | `fc05481b2fca^` | 24K |
| drivers_net_root | drivers/net (root only) | `8a2094d679d9` | 44K |
| net_tipc | net/tipc | `60c253069632^` | 27K |
| sound_core | sound/core | `e1a7bfe38079^` | 45K |
| net_core | net/core | `e6a41c23df0d` | ~50K |

版本号中带 `^` 后缀表示 checkout 到该 commit 的 parent（即 buggy 版本）。

---

## Tools

### SVF (Saber + MTA)

- **工具路径**: `/home/baselines/SVF`
- **LLVM**: SVF 自带的 LLVM 18.1.0 (`/home/baselines/SVF/llvm-18.1.0.obj/bin`)
- **Saber**: 内存安全分析器，检测 memory leak、double-free、use-after-free
  - 命令: `saber -leak -dfree <module.bc>`
- **MTA**: 多线程分析器，检测 data race
  - 命令: `mta <module.bc>`
- 每个模块超时: 600s

### UAFX

- **工具路径**: `/home/LLM4Con/baselines/uafx`
- **LLVM**: LLVM 14.0.4 (`/home/LLM4Con/baselines/uafx_deps/llvm-project-llvmorg-14.0.4/build/bin`)
- **分析 pass**: `libSoundyAliasAnalysis.so`，通过 `opt -dr_checker` 运行
- 专门检测 Use-After-Free
- 每个模块超时: 1800s

---

## Pipeline Architecture

总流程脚本 `run_all_baselines.sh` 串联 5 个阶段：

```
Phase 1: SVF Detection         (run_svf.sh)
    ↓
Phase 2: UAFX Detection        (run_uafx.sh)
    ↓
Phase 3: Extract Findings       (extract_svf_warnings.py + extract_uafx_warnings.py)
    ↓
Phase 4: LLM Recall Analysis   (svf_recall_analyzer.py + uafx_recall_analyzer.py)
    ↓
Phase 5: Summary Output
```

每个阶段的核心步骤（以单个模块为例）：

1. `git checkout <version>` — 切换到对应 buggy 版本
2. `make allmodconfig && make prepare` — 生成 `autoconf.h` 内核头文件
3. `clang -emit-llvm` — 将 .c 文件编译为 LLVM bitcode
4. `llvm-link` — 将所有 .bc 链接为单个模块 .bc
5. 运行分析器（Saber/MTA 或 UAFX `opt -dr_checker`）
6. 提取结构化 findings（JSON）
7. LLM recall 分析：逐 bug 判断 findings 是否能匹配已知 bug

---

## Scripts & Files

### Detection Scripts

| File | Description |
|------|-------------|
| `run_all_baselines.sh` | 总流程脚本，串联所有阶段 |
| `run_svf.sh` | SVF (Saber + MTA) 检测脚本 |
| `run_uafx.sh` | UAFX UAF 检测脚本 |
| `run_racerf.sh` | RacerF 脚本（已弃用，不再运行） |

### Analysis Scripts

| File | Description |
|------|-------------|
| `extract_svf_warnings.py` | 从 SVF Saber/MTA 日志中提取结构化 warnings |
| `extract_uafx_warnings.py` | 从 UAFX 日志中提取 UAF warnings 并去重 |
| `svf_recall_analyzer.py` | SVF findings 的 LLM recall 分析 |
| `uafx_recall_analyzer.py` | UAFX findings 的 LLM recall 分析（仅评估 UAF 类 bug） |

### Output Directories

| Path | Content |
|------|---------|
| `svf/<module>/` | SVF 各模块的 bc_files、saber_output.log、mta_output.log、compile_errors.log |
| `svf/svf_findings.json` | SVF 全部 findings 的结构化 JSON |
| `svf/svf_recall_analysis.json` | SVF recall 分析结果 |
| `uafx/<module>/` | UAFX 各模块的 bc_files、uafx_analysis.log、compile_errors.log |
| `uafx/uafx_findings.json` | UAFX 全部 findings 的结构化 JSON |
| `uafx/uafx_recall_analysis.json` | UAFX recall 分析结果 |

---

## Key Fix: Kernel Header Generation

### Problem

首次运行时，多个模块编译大量失败：

- `net_sctp`: 37% 编译率 — `no member named 'sctp' in 'struct net'`
- `drivers_net_root`: 0% 编译率 — `no member named 'l3mdev_ops'`、`asm/rwonce.h not found`
- `net_core/page_pool.c`: `redefinition of 'page_pool_use_xdp_mem'`

### Root Cause

脚本直接对 git checkout 的内核源码执行 clang 编译，但没有预先执行 `make prepare`。缺少 `include/generated/autoconf.h`，导致所有 `CONFIG_*` 宏未定义，进而导致：

1. 条件编译的 struct 成员缺失（如 `net.sctp`、`net_device.l3mdev_ops`）
2. header 中的 inline stub 与 .c 中的实际实现产生 redefinition 冲突
3. `arch/x86/include/generated/asm/` 下的生成头文件缺失

### Fix

在 `checkout_version()` 后增加 `prepare_kernel_headers()` 函数：

```bash
prepare_kernel_headers() {
    make -C "$KERNEL_SRC" allmodconfig ARCH=x86
    make -C "$KERNEL_SRC" prepare ARCH=x86
}
```

`allmodconfig` 生成的 `autoconf.h` 包含 ~10000 个 CONFIG 宏，覆盖所有子系统。

### Result

修复后编译率显著改善（pipeline 运行中已确认）：

- `net_l2tp`: 7/7 (100%)
- `net_xfrm`: 13/13 (100%)
- `net_sctp`: **32/32 (100%)** ← 之前只有 37%

---

## Current Run Status

### Pipeline Run (2026-03-24)

- **启动时间**: 2026-03-24 00:47:15 CST
- **启动命令**:
  ```bash
  cd /home/ConCord/experiments/baselines
  nohup bash run_all_baselines.sh > run_all.log 2>&1 &
  ```
- **日志位置**: `/home/ConCord/experiments/baselines/run_all.log`
- **查看进度**:
  ```bash
  tail -30 /home/ConCord/experiments/baselines/run_all.log
  ```
- **查看编译状态**:
  ```bash
  grep "Compiled:" /home/ConCord/experiments/baselines/run_all.log
  ```

### Expected Timeline

| Phase | Estimated Time |
|-------|---------------|
| SVF Detection (8 modules) | ~30-60 min |
| UAFX Detection (8 modules) | ~60-120 min |
| Extract Findings | < 1 min |
| LLM Recall Analysis | ~20-30 min |
| **Total** | **~2-4 hours** |

---

## Previous Results (Before Fix)

### UAFX (首次运行, 2026-03-23)

- 编译: 多数模块正常，`drivers_net_root` 和部分 `net_sctp` 文件失败
- 原始 warnings: 278 条，去重后 66 条 unique UAF warnings
- Recall (UAF bugs only): **2 / 23 = 8.7%**
- 匹配的 bug:
  - `SYZBOT-aae58876fb5a1fad` (net/tipc)
  - `SYZBOT-065d0fc357520c8f` (net/l2tp)
- 详细报告: `UAFX_REPORT.md`

### SVF (首次运行, 2026-03-23)

- 编译: 部分模块严重不完整
- Saber 和 MTA 在所有模块上输出 0 findings
- Recall: **0 / N = 0%**

### 预期改善

修复编译后，`net_sctp` (100% vs 37%)、`drivers_net_root`、`net_core` 的编译率应显著提升，可能产生新的 findings 并改善 recall。
