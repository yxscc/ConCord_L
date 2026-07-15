#!/bin/bash
# Combined baseline evaluation pipeline: SVF + UAFX detection + warning extraction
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

# --- Phase 4: Summary ---
log ""
log "=========================================="
log ">>> FINAL SUMMARY"
log "=========================================="

if [ -f "$SCRIPT_DIR/svf/svf_findings.json" ]; then
    svf_total=$(python3 -c "import json; d=json.load(open('$SCRIPT_DIR/svf/svf_findings.json')); print(len(d) if isinstance(d, list) else len(d.get('findings', [])))")
    log "SVF findings extracted:  $svf_total"
else
    log "SVF findings not available"
fi

if [ -f "$SCRIPT_DIR/uafx/uafx_findings.json" ]; then
    uafx_total=$(python3 -c "import json; d=json.load(open('$SCRIPT_DIR/uafx/uafx_findings.json')); print(len(d) if isinstance(d, list) else len(d.get('findings', [])))")
    log "UAFX findings extracted: $uafx_total"
else
    log "UAFX findings not available"
fi

log ""
log "=========================================="
log "Pipeline finished: $(date)"
log "Full log: $MAIN_LOG"
log "=========================================="
