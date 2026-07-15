#!/bin/bash
# UAFX Baseline Evaluation on Real Linux Kernel Modules
# Same modules as ConCord R9 evaluation

set -euo pipefail

KERNEL_SRC="${CONCORD_LINUX_GIT:-/home/ConCord/targets/linux.git}"
LLVM14="${UAFX_LLVM14:-/home/ConCord/baselines/uafx_deps/llvm-project-llvmorg-14.0.4/build/bin}"
UAFX_ROOT="${UAFX_ROOT:-/home/ConCord/baselines/uafx}"
UAFX_SO="$UAFX_ROOT/llvm_analysis/MainAnalysisPasses/build_dir/SoundyAliasAnalysis/libSoundyAliasAnalysis.so"
RESULT_DIR="${CONCORD_UAFX_RESULT_DIR:-/home/ConCord/experiments/baselines/uafx}"
TIMESTAMP=$(date +%Y%m%d_%H%M%S)
LOG_FILE="$RESULT_DIR/uafx_eval_${TIMESTAMP}.log"

CLANG="$LLVM14/clang"
OPT="$LLVM14/opt"
LLVM_LINK="$LLVM14/llvm-link"
LLVM_NM="$LLVM14/llvm-nm"

COMMON_FLAGS="-emit-llvm -c -nostdinc \
    -isystem /usr/lib/gcc/x86_64-linux-gnu/9/include \
    -I${KERNEL_SRC}/arch/x86/include -I${KERNEL_SRC}/arch/x86/include/generated \
    -I${KERNEL_SRC}/include -I${KERNEL_SRC}/arch/x86/include/uapi \
    -I${KERNEL_SRC}/arch/x86/include/generated/uapi \
    -I${KERNEL_SRC}/include/uapi -I${KERNEL_SRC}/include/generated/uapi \
    -include ${KERNEL_SRC}/include/linux/kconfig.h \
    -include ${KERNEL_SRC}/include/linux/compiler_types.h \
    -D__KERNEL__ -DCONFIG_AS_CFI=1 -DCONFIG_AS_CFI_SIGNAL_FRAME=1 \
    -DCONFIG_AS_CFI_SECTIONS=1 \
    -Wno-everything -fno-PIE -m64 -mcmodel=kernel \
    -fno-strict-aliasing -fno-common -fshort-wchar \
    -std=gnu89 -mno-sse -mno-mmx -mno-sse2 -mno-3dnow -mno-avx \
    -mno-80387 -mno-fp-ret-in-387 -mno-red-zone \
    -fno-delete-null-pointer-checks -fno-strict-overflow \
    -fno-stack-protector -O2 -g"

declare -A MODULES
MODULES["net_core"]="net/core"
MODULES["net_l2tp"]="net/l2tp"
MODULES["net_tipc"]="net/tipc"
MODULES["net_xfrm"]="net/xfrm"
MODULES["net_sctp"]="net/sctp"
MODULES["sound_core"]="sound/core"
MODULES["drivers_usb_misc"]="drivers/usb/misc"
MODULES["drivers_net_root"]="drivers/net"

declare -A MODULE_VERSIONS
MODULE_VERSIONS["net_core"]="e6a41c23df0d"
MODULE_VERSIONS["net_l2tp"]="6b9f34239b00^"
MODULE_VERSIONS["net_tipc"]="60c253069632^"
MODULE_VERSIONS["net_xfrm"]="12750abad517^"
MODULE_VERSIONS["net_sctp"]="1d88ba1ebb27^"
MODULE_VERSIONS["sound_core"]="e1a7bfe38079^"
MODULE_VERSIONS["drivers_usb_misc"]="fc05481b2fca^"
MODULE_VERSIONS["drivers_net_root"]="8a2094d679d9"

log() {
    echo "[$(date +%H:%M:%S)] $*" | tee -a "$LOG_FILE"
}

checkout_version() {
    local version="$1"
    log "  Checking out version: $version"

    git -C "$KERNEL_SRC" stash -q >/dev/null 2>&1 || true
    git -C "$KERNEL_SRC" clean -fdx include/generated/ arch/x86/include/generated/ >/dev/null 2>&1 || true

    if ! git -C "$KERNEL_SRC" checkout "$version" >/dev/null 2>&1; then
        log "  Checkout failed: $version"
        return 1
    fi

    local head
    head=$(git -C "$KERNEL_SRC" rev-parse HEAD 2>/dev/null || echo "")
    log "  HEAD: ${head:0:12}"
    return 0
}

prepare_kernel_headers() {
    log "  Preparing kernel headers (make allmodconfig + prepare)..."
    local start=$(date +%s)

    make -C "$KERNEL_SRC" allmodconfig ARCH=x86 >/dev/null 2>&1 || true
    make -C "$KERNEL_SRC" prepare ARCH=x86 >/dev/null 2>&1 || \
        make -C "$KERNEL_SRC" modules_prepare ARCH=x86 >/dev/null 2>&1 || true

    if [ -f "$KERNEL_SRC/include/generated/autoconf.h" ]; then
        log "  autoconf.h generated OK"
    else
        log "  WARNING: autoconf.h not found after prepare"
    fi

    local elapsed=$(( $(date +%s) - start ))
    log "  Kernel headers prepared in ${elapsed}s"
}

compile_module() {
    local mod_name="$1"
    local mod_path="$2"
    local mod_dir="$RESULT_DIR/$mod_name"
    local bc_dir="$mod_dir/bc_files"
    mkdir -p "$bc_dir"

    log "=== Compiling module: $mod_name ($mod_path) ==="

    local c_files
    if [ "$mod_name" = "drivers_net_root" ]; then
        c_files=$(find "$KERNEL_SRC/$mod_path" -maxdepth 1 -name "*.c" 2>/dev/null)
    else
        c_files=$(find "$KERNEL_SRC/$mod_path" -name "*.c" 2>/dev/null)
    fi

    local total=0 success=0 fail=0
    local bc_list=""

    for c_file in $c_files; do
        local base=$(basename "$c_file" .c)
        local rel_path="${c_file#$KERNEL_SRC/}"
        local rel_dir=$(dirname "$rel_path")
        local bc_file="$bc_dir/${base}.bc"
        total=$((total + 1))

        if $CLANG $COMMON_FLAGS \
            -DKBUILD_MODNAME="\"$base\"" \
            -DKBUILD_BASENAME="\"$base\"" \
            -DKBUILD_MODFILE="\"${rel_dir}/${base}\"" \
            "$c_file" -o "$bc_file" 2>>"$mod_dir/compile_errors.log"; then
            success=$((success + 1))
            bc_list="$bc_list $bc_file"
        else
            fail=$((fail + 1))
            log "  FAIL: $rel_path"
        fi
    done

    log "  Compiled: $success/$total (failed: $fail)"

    if [ -n "$bc_list" ]; then
        log "  Linking module .bc ..."
        if $LLVM_LINK $bc_list -o "$mod_dir/${mod_name}_module.bc" 2>>"$mod_dir/compile_errors.log"; then
            log "  Module .bc created: $(ls -lh "$mod_dir/${mod_name}_module.bc" | awk '{print $5}')"
            return 0
        else
            log "  llvm-link FAILED"
            return 1
        fi
    else
        log "  No .bc files to link"
        return 1
    fi
}

generate_entry_config() {
    local mod_dir="$1"
    local mod_name="$2"
    local bc_file="$mod_dir/${mod_name}_module.bc"
    local config_file="$mod_dir/entry_config.txt"

    $LLVM_NM "$bc_file" 2>/dev/null | grep " T " | awk '{print $3}' | \
        grep -v "^_\|^llvm\." > "$config_file"

    local count=$(wc -l < "$config_file")
    log "  Entry points: $count"
}

run_uafx_analysis() {
    local mod_dir="$1"
    local mod_name="$2"
    local bc_file="$mod_dir/${mod_name}_module.bc"
    local config_file="$mod_dir/entry_config.txt"
    local analysis_log="$mod_dir/uafx_analysis.log"

    if [ ! -f "$bc_file" ] || [ ! -f "$config_file" ]; then
        log "  Missing files, skipping analysis"
        return 1
    fi

    log "  Running UAFX analysis (no timeout) ..."
    local start_time=$(date +%s)

    $OPT \
        -load "$UAFX_SO" \
        -enable-new-pm=0 \
        -dr_checker \
        -entryConfig="$config_file" \
        "$bc_file" \
        -o /dev/null > "$analysis_log" 2>&1 || true

    local end_time=$(date +%s)
    local elapsed=$((end_time - start_time))
    log "  Analysis time: ${elapsed}s"

    local uaf_count=0
    if [ -f "$analysis_log" ]; then
        uaf_count=$(grep -c "UseAfterFreeDetector\|UAFDetector" "$analysis_log" 2>/dev/null || echo "0")
    fi
    log "  UAF warnings: $uaf_count"

    echo "$uaf_count" > "$mod_dir/uaf_warning_count.txt"
    echo "$elapsed" > "$mod_dir/analysis_time.txt"
    echo "$uaf_count"
}

main() {
    mkdir -p "$RESULT_DIR"
    log "=========================================="
    log "UAFX Baseline Evaluation"
    log "Started: $(date)"
    log "=========================================="

    local summary_file="$RESULT_DIR/summary_${TIMESTAMP}.txt"
    echo "Module | C Files | Compiled | Module BC | Entry Points | UAF Warnings | Time(s)" > "$summary_file"
    echo "-------|---------|----------|-----------|-------------|-------------|--------" >> "$summary_file"

    for mod_name in "${!MODULES[@]}"; do
        local mod_path="${MODULES[$mod_name]}"
        local mod_version="${MODULE_VERSIONS[$mod_name]}"
        log ""
        log "########## $mod_name ##########"
        log "  Version: $mod_version"

        local mod_dir="$RESULT_DIR/$mod_name"
        mkdir -p "$mod_dir"

        if ! checkout_version "$mod_version"; then
            log "  Version checkout failed, skipping module"
            echo "$mod_name | - | - | CHECKOUT_FAIL | - | - | -" >> "$summary_file"
            continue
        fi

        prepare_kernel_headers

        if compile_module "$mod_name" "$mod_path"; then
            generate_entry_config "$mod_dir" "$mod_name"
            local warnings=$(run_uafx_analysis "$mod_dir" "$mod_name")
            local time_s=$(cat "$mod_dir/analysis_time.txt" 2>/dev/null || echo "N/A")
            local entries=$(wc -l < "$mod_dir/entry_config.txt" 2>/dev/null || echo "0")
            local c_total=$(find "$KERNEL_SRC/$mod_path" -name "*.c" 2>/dev/null | wc -l)
            local bc_count=$(ls "$mod_dir/bc_files/"*.bc 2>/dev/null | wc -l)
            echo "$mod_name | $c_total | $bc_count | YES | $entries | $warnings | $time_s" >> "$summary_file"
        else
            echo "$mod_name | - | - | FAIL | - | - | -" >> "$summary_file"
        fi
    done

    log ""
    log "Restoring kernel tree to master..."
    git -C "$KERNEL_SRC" checkout master >/dev/null 2>&1 || true

    log ""
    log "=========================================="
    log "Summary:"
    cat "$summary_file" | tee -a "$LOG_FILE"
    log "=========================================="
    log "Finished: $(date)"
}

main "$@"
