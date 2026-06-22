#!/bin/bash
# Combined baseline evaluation pipeline: SVF + UAFX detection + recall analysis
# Usage: nohup bash run_all_baselines.sh > run_all.log 2>&1 &

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
TIMESTAMP=$(date +%Y%m%d_%H%M%S)
MAIN_LOG="$SCRIPT_DIR/run_all_${TIMESTAMP}.log"

log() {
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] $*" | tee -a "$MAIN_LOG"
}

log "=========================================="
log "Baseline Evaluation Pipeline"
log "Started: $(date)"
log "=========================================="

# --- Phase 1: SVF Detection ---
log ""
log ">>> PHASE 1: SVF (Saber + MTA) Detection"
log "=========================================="
if bash "$SCRIPT_DIR/run_svf.sh" 2>&1 | tee -a "$MAIN_LOG"; then
    log "SVF detection completed successfully"
else
    log "SVF detection finished (some modules may have failed)"
fi

# --- Phase 2: UAFX Detection ---
log ""
log ">>> PHASE 2: UAFX Detection"
log "=========================================="
if bash "$SCRIPT_DIR/run_uafx.sh" 2>&1 | tee -a "$MAIN_LOG"; then
    log "UAFX detection completed successfully"
else
    log "UAFX detection finished (some modules may have failed)"
fi

# Restore kernel to master after all detections
log ""
log "Restoring kernel tree to master..."
git -C /home/ConCord/targets/linux.git checkout master >/dev/null 2>&1 || true

# --- Phase 3: Extract findings ---
log ""
log ">>> PHASE 3: Extract Findings"
log "=========================================="

log "Extracting SVF warnings..."
python3 "$SCRIPT_DIR/extract_svf_warnings.py" 2>&1 | tee -a "$MAIN_LOG"

log "Extracting UAFX warnings..."
python3 "$SCRIPT_DIR/extract_uafx_warnings.py" 2>&1 | tee -a "$MAIN_LOG"

# --- Phase 4: LLM Recall Analysis ---
log ""
log ">>> PHASE 4: LLM Recall Analysis"
log "=========================================="

log "Running SVF recall analysis..."
python3 "$SCRIPT_DIR/svf_recall_analyzer.py" 2>&1 | tee -a "$MAIN_LOG"

log "Running UAFX recall analysis..."
python3 "$SCRIPT_DIR/uafx_recall_analyzer.py" 2>&1 | tee -a "$MAIN_LOG"

# --- Phase 5: Summary ---
log ""
log "=========================================="
log ">>> FINAL SUMMARY"
log "=========================================="

if [ -f "$SCRIPT_DIR/svf/svf_recall_analysis.json" ]; then
    svf_total=$(python3 -c "import json; d=json.load(open('$SCRIPT_DIR/svf/svf_recall_analysis.json')); print(d['total_bugs'])")
    svf_matched=$(python3 -c "import json; d=json.load(open('$SCRIPT_DIR/svf/svf_recall_analysis.json')); print(d['matched'])")
    log "SVF:  $svf_matched / $svf_total matched"
else
    log "SVF:  recall analysis not available"
fi

if [ -f "$SCRIPT_DIR/uafx/uafx_recall_analysis.json" ]; then
    uafx_total=$(python3 -c "import json; d=json.load(open('$SCRIPT_DIR/uafx/uafx_recall_analysis.json')); print(d['total_uaf_bugs'])")
    uafx_matched=$(python3 -c "import json; d=json.load(open('$SCRIPT_DIR/uafx/uafx_recall_analysis.json')); print(d['matched'])")
    log "UAFX: $uafx_matched / $uafx_total matched (UAF only)"
else
    log "UAFX: recall analysis not available"
fi

log ""
log "=========================================="
log "Pipeline finished: $(date)"
log "Full log: $MAIN_LOG"
log "=========================================="
