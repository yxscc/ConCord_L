#!/bin/bash
# Q3 检测脚本 - 后台运行

set -e
cd /home/ConCord

LOG_DIR="/home/ConCord/experiments/recall/linux_kernel/detection_results_v2"
LINUX_GIT="/home/ConCord/targets/linux.git"
SPECS_DIR="/home/ConCord/experiments/recall/linux_kernel/specs"

echo "========================================" | tee -a ${LOG_DIR}/q3_run.log
echo "Q3 Detection Started at $(date)" | tee -a ${LOG_DIR}/q3_run.log
echo "========================================" | tee -a ${LOG_DIR}/q3_run.log

# 保存原始版本
cd ${LINUX_GIT}
ORIGINAL_COMMIT=$(git rev-parse HEAD)
echo "Original commit: ${ORIGINAL_COMMIT}" | tee -a ${LOG_DIR}/q3_run.log

# ============================================
# CVE-2023-52872 - gsm cleanup race
# ============================================
echo "" | tee -a ${LOG_DIR}/q3_run.log
echo "[1/3] CVE-2023-52872 - gsm cleanup race" | tee -a ${LOG_DIR}/q3_run.log
echo "Fix commit: 19d34b73234af542cc8a218cf398dee73cdb1890" | tee -a ${LOG_DIR}/q3_run.log

cd ${LINUX_GIT}
git checkout 19d34b73234af542cc8a218cf398dee73cdb1890^ 2>&1 | tee -a ${LOG_DIR}/q3_run.log
echo "Checked out to: $(git rev-parse --short HEAD)" | tee -a ${LOG_DIR}/q3_run.log

mkdir -p ${LOG_DIR}/CVE-2023-52872
cd /home/ConCord
conda run -n llm4con python3 concord/main.py \
  -t ${LINUX_GIT}/drivers/tty \
  --spec ${SPECS_DIR}/linux_kernel_topology.concord \
  --spec ${SPECS_DIR}/q3_workqueue_lifecycle_uaf.concord \
  2>&1 | tee ${LOG_DIR}/CVE-2023-52872/detection_output.txt

cp concord_output/report.json ${LOG_DIR}/CVE-2023-52872/ 2>/dev/null || true
cp concord_output/report.sarif ${LOG_DIR}/CVE-2023-52872/ 2>/dev/null || true
echo "CVE-2023-52872 completed at $(date)" | tee -a ${LOG_DIR}/q3_run.log

# ============================================
# CVE-2024-43869 - perf pending task work leak
# ============================================
echo "" | tee -a ${LOG_DIR}/q3_run.log
echo "[2/3] CVE-2024-43869 - perf pending task work leak" | tee -a ${LOG_DIR}/q3_run.log
echo "Fix commit: 104e258a004037bc7dba9f6085c71dad6af57ad4" | tee -a ${LOG_DIR}/q3_run.log

cd ${LINUX_GIT}
git checkout 104e258a004037bc7dba9f6085c71dad6af57ad4^ 2>&1 | tee -a ${LOG_DIR}/q3_run.log
echo "Checked out to: $(git rev-parse --short HEAD)" | tee -a ${LOG_DIR}/q3_run.log

mkdir -p ${LOG_DIR}/CVE-2024-43869
cd /home/ConCord
conda run -n llm4con python3 concord/main.py \
  -t ${LINUX_GIT}/kernel/events \
  --spec ${SPECS_DIR}/linux_kernel_topology.concord \
  --spec ${SPECS_DIR}/q3_workqueue_lifecycle_uaf.concord \
  2>&1 | tee ${LOG_DIR}/CVE-2024-43869/detection_output.txt

cp concord_output/report.json ${LOG_DIR}/CVE-2024-43869/ 2>/dev/null || true
cp concord_output/report.sarif ${LOG_DIR}/CVE-2024-43869/ 2>/dev/null || true
echo "CVE-2024-43869 completed at $(date)" | tee -a ${LOG_DIR}/q3_run.log

# ============================================
# CVE-2025-21970 - mlx5 bridge workqueue crash
# ============================================
echo "" | tee -a ${LOG_DIR}/q3_run.log
echo "[3/3] CVE-2025-21970 - mlx5 bridge workqueue crash" | tee -a ${LOG_DIR}/q3_run.log
echo "Fix commit: 4b8eeed4fb105770ce6dc84a2c6ef953c7b71cbb" | tee -a ${LOG_DIR}/q3_run.log

cd ${LINUX_GIT}
git checkout 4b8eeed4fb105770ce6dc84a2c6ef953c7b71cbb^ 2>&1 | tee -a ${LOG_DIR}/q3_run.log
echo "Checked out to: $(git rev-parse --short HEAD)" | tee -a ${LOG_DIR}/q3_run.log

mkdir -p ${LOG_DIR}/CVE-2025-21970
cd /home/ConCord
conda run -n llm4con python3 concord/main.py \
  -t ${LINUX_GIT}/drivers/net/ethernet/mellanox/mlx5 \
  --spec ${SPECS_DIR}/linux_kernel_topology.concord \
  --spec ${SPECS_DIR}/q3_workqueue_lifecycle_uaf.concord \
  2>&1 | tee ${LOG_DIR}/CVE-2025-21970/detection_output.txt

cp concord_output/report.json ${LOG_DIR}/CVE-2025-21970/ 2>/dev/null || true
cp concord_output/report.sarif ${LOG_DIR}/CVE-2025-21970/ 2>/dev/null || true
echo "CVE-2025-21970 completed at $(date)" | tee -a ${LOG_DIR}/q3_run.log

# ============================================
# 恢复原始版本
# ============================================
echo "" | tee -a ${LOG_DIR}/q3_run.log
echo "Restoring original commit: ${ORIGINAL_COMMIT}" | tee -a ${LOG_DIR}/q3_run.log
cd ${LINUX_GIT}
git checkout ${ORIGINAL_COMMIT} 2>&1 | tee -a ${LOG_DIR}/q3_run.log

echo "" | tee -a ${LOG_DIR}/q3_run.log
echo "========================================" | tee -a ${LOG_DIR}/q3_run.log
echo "Q3 Detection Finished at $(date)" | tee -a ${LOG_DIR}/q3_run.log
echo "========================================" | tee -a ${LOG_DIR}/q3_run.log

# 显示结果摘要
echo "" | tee -a ${LOG_DIR}/q3_run.log
echo "Results Summary:" | tee -a ${LOG_DIR}/q3_run.log
for cve in CVE-2023-52872 CVE-2024-43869 CVE-2025-21970; do
  if [ -f "${LOG_DIR}/${cve}/report.json" ]; then
    total=$(grep -o '"total": [0-9]*' ${LOG_DIR}/${cve}/report.json | head -1 | grep -o '[0-9]*')
    echo "  ${cve}: ${total:-0} findings" | tee -a ${LOG_DIR}/q3_run.log
  else
    echo "  ${cve}: No report generated" | tee -a ${LOG_DIR}/q3_run.log
  fi
done
