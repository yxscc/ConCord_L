#!/bin/bash
# SVF (Saber + MTA) Baseline Evaluation on Real Linux Kernel Modules

set -euo pipefail

KERNEL_SRC="/home/ConCord/targets/linux.git"
SVF_DIR="/home/baselines/SVF"
SVF_LLVM="$SVF_DIR/llvm-18.1.0.obj/bin"
SABER="$SVF_DIR/Release-build/bin/saber"
MTA="$SVF_DIR/Release-build/bin/mta"
RESULT_DIR="/home/ConCord/experiments/baselines/svf"
TIMESTAMP=$(date +%Y%m%d_%H%M%S)
LOG_FILE="$RESULT_DIR/svf_eval_${TIMESTAMP}.log"

CLANG="$SVF_LLVM/clang"
LLVM_LINK="$SVF_LLVM/llvm-link"

COMMON_FLAGS="-emit-llvm -c -nostdinc \
    -isystem /usr/lib/gcc/x86_64-linux-gnu/9/include \
    -I${KERNEL_SRC}/arch/x86/include -I${KERNEL_SRC}/arch/x86/include/generated \
    -I${KERNEL_SRC}/include -I${KERNEL_SRC}/arch/x86/include/uapi \
    -I${KERNEL_SRC}/arch/x86/include/generated/uapi \
    -I${KERNEL_SRC}/include/uapi -I${KERNEL_SRC}/include/generated/uapi \
    -include ${KERNEL_SRC}/include/linux/kconfig.h \
    -include ${KERNEL_SRC}/include/linux/compiler_types.h \
    -D__KERNEL__ -DCONFIG_AS_CFI=1 \
    -Wno-everything -fno-PIE -m64 \
    -fno-strict-aliasing -fno-common -fshort-wchar \
    -std=gnu89 -mno-sse -mno-mmx -mno-sse2 -mno-3dnow -mno-avx \
    -mno-80387 -mno-red-zone \
    -fno-delete-null-pointer-checks -fno-strict-overflow \
    -fno-stack-protector -O0 -g"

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

    log "=== Compiling: $mod_name ($mod_path) ==="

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
        fi
    done

    log "  Compiled: $success/$total (failed: $fail)"

    if [ -n "$bc_list" ]; then
        if $LLVM_LINK $bc_list -o "$mod_dir/${mod_name}_module.bc" 2>>"$mod_dir/compile_errors.log"; then
            log "  Module .bc: $(ls -lh "$mod_dir/${mod_name}_module.bc" | awk '{print $5}')"
            return 0
        fi
    fi
    return 1
}

run_saber() {
    local mod_dir="$1"
    local mod_name="$2"
    local bc_file="$mod_dir/${mod_name}_module.bc"
    local timeout_sec=600

    log "  Running Saber (leak + dfree)..."
    local start=$(date +%s)

    timeout $timeout_sec $SABER -leak -dfree "$bc_file" > "$mod_dir/saber_output.log" 2>&1 || true

    local elapsed=$(( $(date +%s) - start ))
    log "  Saber time: ${elapsed}s"

    local leak_count=$(grep -c "LeakBug\|PartialLeak\|NeverFree" "$mod_dir/saber_output.log" 2>/dev/null || echo "0")
    local dfree_count=$(grep -c "DoubleFree\|DFree" "$mod_dir/saber_output.log" 2>/dev/null || echo "0")
    log "  Saber: leak=$leak_count, dfree=$dfree_count"

    echo "$leak_count" > "$mod_dir/saber_leak_count.txt"
    echo "$dfree_count" > "$mod_dir/saber_dfree_count.txt"
    echo "$elapsed" > "$mod_dir/saber_time.txt"
}

run_mta() {
    local mod_dir="$1"
    local mod_name="$2"
    local bc_file="$mod_dir/${mod_name}_module.bc"
    local timeout_sec=600

    log "  Running MTA (race detection)..."
    local start=$(date +%s)

    timeout $timeout_sec $MTA "$bc_file" > "$mod_dir/mta_output.log" 2>&1 || true

    local elapsed=$(( $(date +%s) - start ))
    log "  MTA time: ${elapsed}s"

    local race_count=$(grep -c "Race\|DataRace\|race" "$mod_dir/mta_output.log" 2>/dev/null || echo "0")
    log "  MTA races: $race_count"

    echo "$race_count" > "$mod_dir/mta_race_count.txt"
    echo "$elapsed" > "$mod_dir/mta_time.txt"
}

main() {
    mkdir -p "$RESULT_DIR"
    log "=========================================="
    log "SVF (Saber + MTA) Baseline Evaluation"
    log "Started: $(date)"
    log "=========================================="

    export LD_LIBRARY_PATH="$SVF_DIR/Release-build/lib:${LD_LIBRARY_PATH:-}"

    for mod_name in net_l2tp net_xfrm net_sctp drivers_usb_misc drivers_net_root net_tipc sound_core net_core; do
        local mod_path="${MODULES[$mod_name]}"
        local mod_version="${MODULE_VERSIONS[$mod_name]}"
        local mod_dir="$RESULT_DIR/$mod_name"
        mkdir -p "$mod_dir"

        log ""
        log "########## $mod_name ##########"
        log "  Version: $mod_version"

        if ! checkout_version "$mod_version"; then
            log "  Version checkout failed, skipping module"
            continue
        fi

        prepare_kernel_headers

        if compile_module "$mod_name" "$mod_path"; then
            run_saber "$mod_dir" "$mod_name"
            run_mta "$mod_dir" "$mod_name"
        else
            log "  Compilation failed, skipping analysis"
        fi
    done

    log ""
    log "Restoring kernel tree to master..."
    git -C "$KERNEL_SRC" checkout master >/dev/null 2>&1 || true

    log ""
    log "=========================================="
    log "Summary:"
    printf "%-20s %8s %8s %8s %8s %8s\n" "Module" "Leaks" "DFree" "Races" "SaberT" "MtaT" | tee -a "$LOG_FILE"
    for mod_name in net_l2tp net_xfrm net_sctp drivers_usb_misc drivers_net_root net_tipc sound_core net_core; do
        local d="$RESULT_DIR/$mod_name"
        local leaks=$(cat "$d/saber_leak_count.txt" 2>/dev/null || echo "-")
        local dfree=$(cat "$d/saber_dfree_count.txt" 2>/dev/null || echo "-")
        local races=$(cat "$d/mta_race_count.txt" 2>/dev/null || echo "-")
        local st=$(cat "$d/saber_time.txt" 2>/dev/null || echo "-")
        local mt=$(cat "$d/mta_time.txt" 2>/dev/null || echo "-")
        printf "%-20s %8s %8s %8s %8s %8s\n" "$mod_name" "$leaks" "$dfree" "$races" "${st}s" "${mt}s" | tee -a "$LOG_FILE"
    done
    log "=========================================="
    log "Finished: $(date)"
}

main "$@"
