#!/bin/bash
# Re-run UAFX for the 3 modules that previously timed out (no timeout limit)
# Then re-extract findings and re-run recall analysis

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
KERNEL_SRC="/home/ConCord/targets/linux.git"
LLVM14="/home/LLM4Con/baselines/uafx_deps/llvm-project-llvmorg-14.0.4/build/bin"
UAFX_ROOT="/home/LLM4Con/baselines/uafx"
UAFX_SO="$UAFX_ROOT/llvm_analysis/MainAnalysisPasses/build_dir/SoundyAliasAnalysis/libSoundyAliasAnalysis.so"
RESULT_DIR="$SCRIPT_DIR/uafx"
TIMESTAMP=$(date +%Y%m%d_%H%M%S)
LOG_FILE="$SCRIPT_DIR/rerun_uafx_${TIMESTAMP}.log"

OPT="$LLVM14/opt"
LLVM_NM="$LLVM14/llvm-nm"

TIMEOUT_MODULES=("net_tipc" "sound_core" "net_sctp")

declare -A MODULE_PATHS
MODULE_PATHS["net_tipc"]="net/tipc"
MODULE_PATHS["sound_core"]="sound/core"
MODULE_PATHS["net_sctp"]="net/sctp"

declare -A MODULE_VERSIONS
MODULE_VERSIONS["net_tipc"]="60c253069632^"
MODULE_VERSIONS["sound_core"]="e1a7bfe38079^"
MODULE_VERSIONS["net_sctp"]="1d88ba1ebb27^"

log() {
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] $*" | tee -a "$LOG_FILE"
}

log "=========================================="
log "UAFX Re-run: timeout modules (NO timeout limit)"
log "Modules: ${TIMEOUT_MODULES[*]}"
log "=========================================="

for mod_name in "${TIMEOUT_MODULES[@]}"; do
    mod_dir="$RESULT_DIR/$mod_name"
    bc_file="$mod_dir/${mod_name}_module.bc"
    config_file="$mod_dir/entry_config.txt"

    log ""
    log "########## $mod_name ##########"

    if [ ! -f "$bc_file" ]; then
        log "  ERROR: $bc_file not found, skipping"
        continue
    fi

    if [ ! -f "$config_file" ]; then
        log "  Regenerating entry config..."
        $LLVM_NM "$bc_file" 2>/dev/null | grep " T " | awk '{print $3}' | \
            grep -v "^_\|^llvm\." > "$config_file"
    fi

    local_entries=$(wc -l < "$config_file")
    log "  BC file: $(ls -lh "$bc_file" | awk '{print $5}')"
    log "  Entry points: $local_entries"
    log "  Running UAFX analysis (NO timeout)..."

    start_time=$(date +%s)

    $OPT \
        -load "$UAFX_SO" \
        -enable-new-pm=0 \
        -dr_checker \
        -entryConfig="$config_file" \
        "$bc_file" \
        -o /dev/null > "$mod_dir/uafx_analysis.log" 2>&1 || true

    end_time=$(date +%s)
    elapsed=$((end_time - start_time))
    log "  Analysis time: ${elapsed}s"

    uaf_count=0
    if [ -f "$mod_dir/uafx_analysis.log" ]; then
        uaf_count=$(grep -c "UseAfterFreeDetector\|UAFDetector" "$mod_dir/uafx_analysis.log" 2>/dev/null || echo "0")
    fi
    log "  UAF warnings: $uaf_count"

    echo "$uaf_count" > "$mod_dir/uaf_warning_count.txt"
    echo "$elapsed" > "$mod_dir/analysis_time.txt"
done

log ""
log "=========================================="
log "Re-extracting all UAFX findings..."
log "=========================================="
python3 "$SCRIPT_DIR/extract_uafx_warnings.py" 2>&1 | tee -a "$LOG_FILE"

log ""
log "=========================================="
log "Re-running UAFX recall analysis..."
log "=========================================="
python3 "$SCRIPT_DIR/uafx_recall_analyzer.py" 2>&1 | tee -a "$LOG_FILE"

log ""
log "=========================================="
log "Done: $(date)"

if [ -f "$SCRIPT_DIR/uafx/uafx_recall_analysis.json" ]; then
    uafx_total=$(python3 -c "import json; d=json.load(open('$SCRIPT_DIR/uafx/uafx_recall_analysis.json')); print(d['total_uaf_bugs'])")
    uafx_matched=$(python3 -c "import json; d=json.load(open('$SCRIPT_DIR/uafx/uafx_recall_analysis.json')); print(d['matched'])")
    log "UAFX Recall: $uafx_matched / $uafx_total matched"
fi

log "=========================================="
