# ConCord 快速开始

## 1. 你想快速创建环境并测试

```bash
# 进入项目目录
cd /home/ConCord

# 创建 conda 环境
./setup_conda.sh

# 激活环境
conda activate concord

# 运行整体测试
python test_overall.py
```

## 2. 你想测试 Gremlin 连接

```bash
# 确保 conda 环境已激活
conda activate concord

# 测试连接到 Gremlin Server (211.71.15.47:7687)
python -m concord test
```

如果连接成功，你会看到：
- CPG 节点和边的数量
- 节点类型统计
- 并发相关信息（线程创建点、同步原语等）

## 3. 你想运行一个简单示例

```bash
# 确保 conda 环境已激活
conda activate concord

# 运行示例
python examples/simple_test.py
```

## 4. 你想查看项目结构

```bash
tree -L 3 -I '__pycache__|*.pyc' ConCord/
```

或使用：

```bash
find ConCord/ -name "*.py" -type f | head -20
```

## 常用命令

```bash
# 创建环境
make setup

# 删除环境
make env-remove

# 运行测试
make test-gremlin

# 清理缓存
make clean
```

## 下一步

- 阅读 [README.md](README.md) 了解项目概览
- 阅读 [SETUP.md](SETUP.md) 了解详细设置
- 阅读 [STATUS.md](STATUS.md) 了解开发状态
