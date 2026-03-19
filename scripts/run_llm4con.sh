#!/usr/bin/env bash
set -euo pipefail

# Run a command inside the llm4con conda environment.
# Usage:
#   /home/ConCord/scripts/run_llm4con.sh python3 /home/ConCord/concord/main.py -t ... --spec-dir /home/ConCord/specs

source "$(conda info --base)/etc/profile.d/conda.sh"
conda activate llm4con

exec "$@"

