#!/bin/bash
# RacerF (Frama-C -racer) Baseline Evaluation on Real Linux Kernel Modules
# Same modules as ConCord R9 evaluation

set -euo pipefail

KERNEL_SRC="/home/ConCord/targets/linux.git"
RESULT_DIR="/home/ConCord/experiments/baselines/racerf"
TIMESTAMP=$(date +%Y%m%d_%H%M%S)
LOG_FILE="$RESULT_DIR/racerf_eval_${TIMESTAMP}.log"

GCC_PREPROCESS_FLAGS="-E -nostdinc \
    -isystem /usr/lib/gcc/x86_64-linux-gnu/9/include \
    -I${KERNEL_SRC}/arch/x86/include -I${KERNEL_SRC}/arch/x86/include/generated \
    -I${KERNEL_SRC}/include -I${KERNEL_SRC}/arch/x86/include/uapi \
    -I${KERNEL_SRC}/arch/x86/include/generated/uapi \
    -I${KERNEL_SRC}/include/uapi -I${KERNEL_SRC}/include/generated/uapi \
    -include ${KERNEL_SRC}/include/linux/kconfig.h \
    -include ${KERNEL_SRC}/include/linux/compiler_types.h \
    -D__KERNEL__ -DCONFIG_AS_CFI=1 -DCONFIG_AS_CFI_SIGNAL_FRAME=1 \
    -DCONFIG_AS_CFI_SECTIONS=1"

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

    if ! git -C "$KERNEL_SRC" checkout "$version" >/dev/null 2>&1; then
        log "  Checkout failed: $version"
        return 1
    fi

    local head
    head=$(git -C "$KERNEL_SRC" rev-parse HEAD 2>/dev/null || echo "")
    log "  HEAD: ${head:0:12}"
    return 0
}

preprocess_file() {
    local c_file="$1"
    local out_file="$2"
    local base=$(basename "$c_file" .c)

    gcc $GCC_PREPROCESS_FLAGS \
        -DKBUILD_MODNAME="\"$base\"" \
        -DKBUILD_BASENAME="\"$base\"" \
        -DKBUILD_MODFILE="\"$base\"" \
        "$c_file" -o "$out_file" 2>/dev/null
}

run_racerf_on_file() {
    local i_file="$1"
    local result_file="$2"
    local timeout_sec=300  # 5 min per file

    timeout $timeout_sec frama-c -racer "$i_file" > "$result_file" 2>&1 || true
}

count_race_warnings() {
    local result_file="$1"
    if [ -f "$result_file" ]; then
        grep -c "\[racer\]\|potential data race\|race condition\|RACE\|Warning.*race\|Warning.*shared" "$result_file" 2>/dev/null || echo "0"
    else
        echo "0"
    fi
}

process_module() {
    local mod_name="$1"
    local mod_path="$2"
    local mod_dir="$RESULT_DIR/$mod_name"
    local pp_dir="$mod_dir/preprocessed"
    local res_dir="$mod_dir/results"
    mkdir -p "$pp_dir" "$res_dir"

    log "=== Processing module: $mod_name ($mod_path) ==="

    local c_files
    if [ "$mod_name" = "drivers_net_root" ]; then
        c_files=$(find "$KERNEL_SRC/$mod_path" -maxdepth 1 -name "*.c" 2>/dev/null)
    else
        c_files=$(find "$KERNEL_SRC/$mod_path" -name "*.c" 2>/dev/null)
    fi

    local total=0 pp_ok=0 pp_fail=0
    local parse_ok=0 parse_fail=0
    local total_warnings=0

    for c_file in $c_files; do
        local base=$(basename "$c_file" .c)
        local i_file="$pp_dir/${base}.i"
        local result_file="$res_dir/${base}_racer.txt"
        total=$((total + 1))

        # Step 1: preprocess
        if preprocess_file "$c_file" "$i_file"; then
            pp_ok=$((pp_ok + 1))
        else
            pp_fail=$((pp_fail + 1))
            echo "PREPROCESS_FAILED" > "$result_file"
            continue
        fi

        # Step 2: run frama-c -racer
        run_racerf_on_file "$i_file" "$result_file"

        # Check if frama-c parsed it successfully
        if grep -q "Frama-C aborted\|User Error\|syntax error" "$result_file" 2>/dev/null; then
            parse_fail=$((parse_fail + 1))
            log "  PARSE_FAIL: $base"
        else
            parse_ok=$((parse_ok + 1))
            local w=$(count_race_warnings "$result_file")
            total_warnings=$((total_warnings + w))
            if [ "$w" -gt 0 ]; then
                log "  $base: $w warnings"
            fi
        fi

        # Clean up large preprocessed file
        rm -f "$i_file"
    done

    log "  Files: $total | Preprocessed: $pp_ok | Parsed: $parse_ok | Parse failed: $parse_fail"
    log "  Total race warnings: $total_warnings"

    echo "$total" > "$mod_dir/total_files.txt"
    echo "$pp_ok" > "$mod_dir/preprocessed_count.txt"
    echo "$parse_ok" > "$mod_dir/parsed_count.txt"
    echo "$parse_fail" > "$mod_dir/parse_fail_count.txt"
    echo "$total_warnings" > "$mod_dir/warning_count.txt"
}

main() {
    mkdir -p "$RESULT_DIR"
    log "=========================================="
    log "RacerF (Frama-C -racer) Baseline Evaluation"
    log "Started: $(date)"
    log "=========================================="

    local summary_file="$RESULT_DIR/summary_${TIMESTAMP}.txt"
    echo "Module | C Files | Preprocessed | Parsed by Frama-C | Race Warnings" > "$summary_file"
    echo "-------|---------|-------------|-------------------|---------------" >> "$summary_file"

    for mod_name in "${!MODULES[@]}"; do
        local mod_path="${MODULES[$mod_name]}"
        local mod_version="${MODULE_VERSIONS[$mod_name]}"
        log ""
        log "########## $mod_name ##########"
        log "  Version: $mod_version"

        if ! checkout_version "$mod_version"; then
            log "  Version checkout failed, skipping module"
            echo "$mod_name | - | - | CHECKOUT_FAIL | -" >> "$summary_file"
            continue
        fi

        process_module "$mod_name" "$mod_path"

        local total=$(cat "$RESULT_DIR/$mod_name/total_files.txt" 2>/dev/null || echo "0")
        local pp=$(cat "$RESULT_DIR/$mod_name/preprocessed_count.txt" 2>/dev/null || echo "0")
        local parsed=$(cat "$RESULT_DIR/$mod_name/parsed_count.txt" 2>/dev/null || echo "0")
        local warnings=$(cat "$RESULT_DIR/$mod_name/warning_count.txt" 2>/dev/null || echo "0")
        echo "$mod_name | $total | $pp | $parsed | $warnings" >> "$summary_file"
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
