# ConCord: 轻量级并发缺陷检测工具

ConCord 是 ConCodeQL 的轻量级 Python 重构版本，专注于并发缺陷检测，去除了对 LLVM IR 编译的依赖。

## 核心特性

- ✅ **轻量级设计**: 无需 LLVM 编译，直接从源码或 CPG 格式工作
- ✅ **CPG 解析**: 支持 DOT 格式的 Code Property Graph
- ✅ **并发分析**: 实现 CCPG (Concurrent Code Property Graph) 构建
- ✅ **并发检测**: 包含数据竞争、Use-After-Free 等并发漏洞检测
- ✅ **Python 原生**: 完全用 Python 实现，易于扩展和维护

## 项目结构

```
ConCord/
├── concord/                    # 核心模块
│   ├── cpg/                   # CPG 数据结构
│   │   ├── __init__.py
│   │   ├── node.py           # CPG 节点
│   │   ├── edge.py           # CPG 边
│   │   └── cpg.py            # CPG 图
│   ├── parser/               # CPG 解析器
│   │   ├── __init__.py
│   │   └── gremlin_loader.py # Gremlin Server 加载器
│   ├── ccpg/                 # 并发 CPG
│   │   ├── __init__.py
│   │   ├── ccpg_node.py
│   │   ├── ccpg_edge.py
│   │   └── ccpg_builder.py
│   ├── analyzer/             # 分析器
│   │   ├── __init__.py
│   │   ├── thread_analyzer.py
│   │   └── data_race_detector.py
│   └── __init__.py
├── examples/                 # 示例代码
├── tests/                    # 测试用例
├── README.md
└── requirements.txt
```

## 安装

推荐使用 conda 创建虚拟环境：

```bash
cd /home/ConCord
./setup_conda.sh    # 创建 conda 环境
conda activate concord  # 激活环境
```

或者使用 pip：

```bash
pip install -r requirements.txt
```

详细设置说明请查看 [SETUP.md](SETUP.md)。

## 使用方法

### 方式1: 命令行接口

```bash
# 分析模式（从Gremlin Server加载CPG并检测竞争）
conda activate concord
python -m concord analyze --host 211.71.15.47 --port 7687
```

### 方式2: 完整分析（带结果输出）

```bash
# 运行完整分析并生成报告
conda activate concord
python run_analysis.py

# 结果输出到：concord_output/项目名_时间戳/
```

### 输出文件

运行分析后会在`concord_output/`目录下生成：
- `summary.txt` - 分析摘要
- `data_races.txt` - 数据竞争报告（文本格式）
- `data_races.json` - 数据竞争报告（JSON格式）
- `thread-creation-tree.dot` - 线程创建树（可用Graphviz可视化）
- `events.txt` - 事件列表
- `locksets.txt` - 锁集信息

## 技术架构

### 数据流

```
源代码 → C2Graph → Gremlin Server
               ↓
    [ConCord Gremlin 加载器]
               ↓
          内存 CPG
               ↓
    [CCPG 构建器]
               ↓
          并发 CPG
               ↓
    [并发分析器]
               ↓
        检测结果
```

### 核心特性

1. **轻量级 CPG**: 基于 C2Graph 的语句级别 CPG
2. **Gremlin 集成**: 直接从 Gremlin Server 读取 CPG 数据
3. **无编译依赖**: 不需要 LLVM IR 或 bitcode

### 核心组件

1. **CPG 模块**: 定义节点、边和图的基本数据结构
2. **解析器**: 读取 DOT 格式的 CPG 文件
3. **CCPG 模块**: 在 CPG 基础上构建并发信息
4. **分析器**: 实现并发漏洞检测算法

## 开发计划

- [x] 项目结构和基础模块
- [x] CPG 数据结构实现
- [x] Gremlin加载器
- [x] CCPG 构建（事件提取、线程分析、锁集分析、HB图）
- [x] 并发位置分析器（参考ConCodeQL设计）
- [x] 数据竞争检测（带共享变量过滤和去重）
- [x] 结果输出模块
- [ ] 锁集分析改进（上下文敏感）
- [ ] Use-After-Free 检测
- [ ] 线程实例化优化

## 测试验证

### Aget bwritten数据竞争检测 ✓

成功检测到Signal.c:62无锁读与Download.c有锁写之间的竞争：
- 原始检测：1,857处竞争
- 共享变量过滤：38个候选变量
- 去重后：239处竞争
- bwritten：15处（含关键的Signal.c:62竞争）

详见：`SUCCESS_REPORT.md` 和 `IMPROVEMENT_PROCESS.md`

## 与 ConCodeQL 的对比

| 特性 | ConCodeQL | ConCord |
|------|-----------|---------|
| 语言 | C++ | Python |
| LLVM 依赖 | ✅ 需要 | ❌ 不需要 |
| 编译需求 | ✅ Clang/LLVM | ❌ 无需编译 |
| 并发判定 | 位置范围（上下文敏感） | 位置范围（已实现） |
| 锁集分析 | 函数级（上下文敏感） | 函数级（待改进） |
| 共享变量识别 | 全局变量+指针分析 | 多线程访问 |
| 性能 | 高性能 | 中等（更易维护） |
| 可扩展性 | 中等 | 高 |
| 上手难度 | 高 | 低 |

## 许可证

MIT License
