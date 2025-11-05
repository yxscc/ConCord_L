.PHONY: help setup test test-gremlin install clean env-create env-remove

help:
	@echo "ConCord - 可用命令:"
	@echo ""
	@echo "  make setup          - 创建 conda 环境并安装依赖"
	@echo "  make install        - 安装 Python 依赖 (在 conda 环境中)"
	@echo "  make test           - 运行单元测试"
	@echo "  make test-gremlin   - 测试 Gremlin 连接"
	@echo "  make env-create     - 创建 conda 环境"
	@echo "  make env-remove     - 删除 conda 环境"
	@echo "  make clean          - 清理缓存文件"

setup: env-create
	@echo "环境设置完成，请运行: conda activate concord"

env-create:
	@echo "创建 conda 环境..."
	conda env create -f environment.yml
	@echo ""
	@echo "环境创建成功！运行以下命令激活:"
	@echo "  conda activate concord"

env-remove:
	@echo "删除 conda 环境..."
	conda env remove -n concord -y

install:
	pip install -r requirements.txt

test:
	python -m pytest tests/ -v

test-gremlin:
	python -m concord.test_gremlin

clean:
	find . -type d -name "__pycache__" -exec rm -r {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete
	find . -type d -name "*.egg-info" -exec rm -r {} + 2>/dev/null || true
	find . -type d -name ".pytest_cache" -exec rm -r {} + 2>/dev/null || true