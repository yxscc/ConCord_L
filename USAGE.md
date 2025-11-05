# ConCord 使用指南

## 快速开始

### 1. 安装依赖

```bash
cd /home/ConCord
pip install -r requirements.txt
```

### 2. 确保 Gremlin Server 运行

ConCord 需要从 Gremlin Server 读取 CPG 数据，首先确保 C2Graph 已经生成数据。

```bash
# 检查 Gremlin Server 是否运行
curl -X POST http://localhost:8182 \
  -H "Content-Type: application/json" \
  -d '{"gremlin":"g.V().count()"}'
```

### 3. 测试连接

```bash
# 测试 Gremlin 连接和 CPG 加载
python -m concord test

# 或指定主机和端口
python -m concord test localhost 8182
```

### 4. 运行示例

```bash
# 运行简单示例
python examples/simple_test.py
```

## 从 C2Graph 配置文件加载

如果 C2Graph 已经在 `/home/C2Graph` 目录中，你可以使用配置文件：

```bash
# 在 GremlinLoader 中添加方法
from concord.parser import GremlinLoader

loader = GremlinLoader()
cpg = loader.load_from_config("/home/C2Graph/config.json")
```

## 工作原理

```
1. C2Graph 解析 C/C++ 源码，生成 CPG 并存储到 Gremlin Server
2. ConCord 通过 HTTP REST API 从 Gremlin Server 读取 CPG
3. ConCord 在内存中构建 CPG 对象
4. ConCord 构建 CCPG（并发相关信息）
5. ConCord 进行并发分析
```

## 故障排查

### 问题 1: 无法连接到 Gremlin Server

**症状**: `Connection refused` 或超时

**解决方案**:
```bash
# 检查 Gremlin Server 是否运行
ps aux | grep gremlin

# 检查端口是否开放
netstat -tuln | grep 8182
```

### 问题 2: CPG 图中没有数据

**症状**: 节点数为 0

**解决方案**:
```bash
# 重新运行 C2Graph 生成 CPG
cd /home/C2Graph
java -Xmx64g -cp "target/classes:lib/*:$(cat classpath.txt)" org.c2graph.Main
```

### 问题 3: 导入错误

**症状**: `ModuleNotFoundError: No module named 'concord'`

**解决方案**:
```bash
# 确保在项目根目录下运行
cd /home/ConCord

# 或者使用 PYTHONPATH
export PYTHONPATH=/home/ConCord:$PYTHONPATH
```

## 下一步

- [ ] 实现数据竞争检测器
- [ ] 实现 Use-After-Free 检测器
- [ ] 添加更多分析工具
- [ ] 完善文档
