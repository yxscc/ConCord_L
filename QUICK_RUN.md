# 🚀 ConCord 快速运行指南

## 一键运行测试

```bash
# 1. 激活环境
conda activate concord

# 2. 生成CPG
cd /home/ConCord/C2Graph
java -Xmx4g -cp "target/classes:lib/*:$(cat classpath.txt)" org.c2graph.Main

# 3. 运行测试
cd /home/ConCord
python test_websocket.py
```

## 预期输出

```
======================================================================
  测试WebSocket连接和CPG加载
======================================================================

连接到: 211.71.15.47:7687

1. 测试连接...
   ✓ 连接成功

2. 查询数据库状态...
   节点数: 27
   边数: 67

3. 加载CPG...
   ✓ CPG加载成功
   节点数: 27
   边数: 67

4. 节点类型分布:
   Code: 27

5. 样本节点...

6. 构建CCPG...
   ✓ CCPG构建完成
   线程创建点: 1
   共享变量数: 0
   同步原语数: 2

7. 并发特性分析:
   线程创建点 (1):
   [1] pthread_create(&threads[i], NULL, thread_function, &thread_ids[i])

   互斥锁操作 (2):
   [1] pthread_mutex_lock(&counter_mutex)
   [2] pthread_mutex_unlock(&counter_mutex)

======================================================================
  ✓✓✓ 测试成功！完整流程验证通过！
======================================================================
```

## 配置说明

### C2Graph配置 (`C2Graph/config.json`)
```json
{
  "project": "/home/ConCord/test_samples/",
  "host": "211.71.15.47",
  "port": 7687,
  "dir": "."
}
```

**重要**: 
- 使用 **7687端口** (WebSocket)
- 不是8182端口 (HTTP REST API)

## 分析自己的C项目

### 1. 准备C源码
```bash
mkdir -p /home/ConCord/my_project
# 将你的C源文件放到这个目录
```

### 2. 修改配置
编辑 `/home/ConCord/C2Graph/config.json`:
```json
{
  "project": "/home/ConCord/my_project/",
  "host": "211.71.15.47",
  "port": 7687,
  "dir": ".",
  "includePath": [
    "/usr/include",
    "/usr/local/include"
  ]
}
```

### 3. 运行分析
```bash
# 生成CPG
cd /home/ConCord/C2Graph
java -Xmx4g -cp "target/classes:lib/*:$(cat classpath.txt)" org.c2graph.Main

# 分析结果
cd /home/ConCord
python test_websocket.py
```

## 常见问题

### Q: 连接失败怎么办？
```bash
# 检查Gremlin Server状态
telnet 211.71.15.47 7687

# 检查Docker容器
docker ps | grep gremlin
```

### Q: CPG数据为空？
重新运行C2Graph，确保没有错误信息。

### Q: 导入错误？
```bash
conda activate concord
pip install gremlinpython==3.7.0
```

## 文件说明

- `test_samples/simple_concurrent.c` - 测试用的并发C程序
- `test_websocket.py` - WebSocket测试脚本
- `concord/parser/gremlin_ws_loader.py` - WebSocket CPG加载器
- `SUCCESS_REPORT.md` - 详细的测试报告

## 下一步

查看详细文档：
- `README.md` - 项目概览
- `SUCCESS_REPORT.md` - 完整测试报告
- `DEPLOYMENT_GUIDE.md` - 部署指南
- `STATUS.md` - 开发状态

