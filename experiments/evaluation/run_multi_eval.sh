#!/bin/bash
# 批量运行多个模块的评估，验证 LDG 优化后的召回率

TIMESTAMP=$(date +%Y%m%d_%H%M%S)
LOG_DIR="/home/ConCord/experiments/evaluation/results/multi_eval_${TIMESTAMP}"
mkdir -p "$LOG_DIR"

echo "=== Multi-Module Evaluation ===" | tee "$LOG_DIR/summary.log"
echo "Timestamp: $TIMESTAMP" | tee -a "$LOG_DIR/summary.log"
echo "" | tee -a "$LOG_DIR/summary.log"

# 定义要评估的模块
MODULES=("net/core" "drivers/net_root" "fs/btrfs")

for module in "${MODULES[@]}"; do
    echo "========================================" | tee -a "$LOG_DIR/summary.log"
    echo "Starting evaluation for: $module" | tee -a "$LOG_DIR/summary.log"
    echo "Time: $(date)" | tee -a "$LOG_DIR/summary.log"
    echo "" | tee -a "$LOG_DIR/summary.log"
    
    # 将模块名中的 / 替换为 _ 用于日志文件名
    module_safe=$(echo "$module" | tr '/' '_')
    
    # 运行评估
    python3 /home/ConCord/experiments/evaluation/run_module_eval.py --module "$module" \
        2>&1 | tee "$LOG_DIR/${module_safe}.log"
    
    echo "" | tee -a "$LOG_DIR/summary.log"
    echo "Completed: $module" | tee -a "$LOG_DIR/summary.log"
    echo "Time: $(date)" | tee -a "$LOG_DIR/summary.log"
    echo "" | tee -a "$LOG_DIR/summary.log"
done

echo "========================================" | tee -a "$LOG_DIR/summary.log"
echo "All evaluations completed!" | tee -a "$LOG_DIR/summary.log"
echo "Results in: $LOG_DIR" | tee -a "$LOG_DIR/summary.log"
