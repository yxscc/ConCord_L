#!/bin/bash
# -*- coding: utf-8 -*-
# ConCord 环境设置脚本

set -e

echo "=========================================="
echo "ConCord - Conda 环境设置"
echo "=========================================="

# 检查 conda 是否安装
if ! command -v conda &> /dev/null; then
    echo "错误: 未安装 conda"
    echo "请先安装 Anaconda 或 Miniconda"
    echo "下载地址: https://www.anaconda.com/download"
    exit 1
fi

echo "✓ 检测到 conda"

# 创建环境
echo ""
echo "创建 conda 环境..."
conda env create -f environment.yml

echo ""
echo "=========================================="
echo "✓ 环境创建成功！"
echo "=========================================="
echo ""
echo "激活环境:"
echo "  conda activate concord"
echo ""
echo "测试安装:"
echo "  python test_overall.py"
echo ""
echo "或测试 Gremlin 连接:"
echo "  python -m concord test"
echo ""
