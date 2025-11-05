# ConCord 环境设置指南

## 使用 Conda（推荐）

### 1. 创建虚拟环境

```bash
cd /home/ConCord

# 方法 1: 使用 setup 脚本（推荐）
./setup_conda.sh

# 方法 2: 使用 Makefile
make setup

# 方法 3: 手动创建
conda env create -f environment.yml
```

### 2. 激活环境

```bash
conda activate concord
```

### 3. 测试安装

```bash
# 测试模块导入和基本功能
python test_overall.py

# 测试 Gremlin 连接（需要 Gremlin Server 运行在 211.71.15.47:7687）
python -m concord test
```

### 4. 运行示例

```bash
python examples/simple_test.py
```

## 使用 pip（替代方案）

如果不使用 conda，可以直接使用 pip：

```bash
# 创建虚拟环境
python -m venv venv

# 激活环境
source venv/bin/activate  # Linux/Mac
# 或
venv\Scripts\activate  # Windows

# 安装依赖
pip install -r requirements.txt
```

## 环境配置

### Gremlin Server 配置

默认配置：
- 主机: `211.71.15.47`
- 端口: `7687`

如需修改，编辑 `concord/config.py` 或使用命令行参数：

```bash
python -m concord test <host> <port>
```

## 管理环境

### 删除环境

```bash
# 使用 Makefile
make env-remove

# 或手动删除
conda env remove -n concord
```

### 重新创建环境

```bash
make env-remove
make env-create
```

## 故障排查

### 问题 1: conda 命令未找到

```bash
# 检查 conda 是否正确添加到 PATH
which conda

# 如果未安装，请安装 Anaconda 或 Miniconda
# https://www.anaconda.com/download
```

### 问题 2: 环境创建失败

```bash
# 更新 conda
conda update -n base -c defaults conda

# 清理缓存
conda clean --all

# 重新创建
make env-remove
make env-create
```

### 问题 3: 无法连接到 Gremlin Server

```bash
# 检查 Gremlin Server 是否运行
curl -X POST http://211.71.15.47:7687 \
  -H "Content-Type: application/json" \
  -d '{"gremlin":"g.V().count()"}'

# 检查网络连接
ping 211.71.15.47
telnet 211.71.15.47 7687
```

## 开发工具

### 代码格式化

```bash
# 安装格式化工具（可选）
pip install black

# 格式化代码
black concord/
```

### 代码检查

```bash
# 安装检查工具（可选）
pip install flake8 pylint

# 运行检查
flake8 concord/
```
