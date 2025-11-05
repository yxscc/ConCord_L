#!/usr/bin/env python3
"""
简单的 CPG 加载和检查示例

演示如何：
1. 连接到 Gremlin Server
2. 加载 CPG
3. 浏览 CPG 数据
4. 构建 CCPG
"""

from concord.parser import GremlinLoader
from concord.ccpg import CCPGBuilder


def main():
    # 配置 Gremlin Server
    host = "211.71.15.47"
    port = 8182
    
    print("=" * 70)
    print("ConCord - 简单的 CPG 加载示例")
    print("=" * 70)
    
    # 创建加载器
    loader = GremlinLoader(host=host, port=port)
    
    # 测试连接
    print("\n1. 测试连接...")
    if not loader.test_connection():
        print("错误: 无法连接到 Gremlin Server")
        print("\n请确保：")
        print("  1. Gremlin Server 正在运行")
        print("  2. C2Graph 已经生成 CPG 数据")
        return
    
    print("✓ 连接成功")
    
    # 加载 CPG
    print("\n2. 加载 CPG...")
    cpg = loader.load_cpg()
    
    print(f"✓ 加载完成: {cpg.size()[0]} 个节点, {cpg.size()[1]} 条边")
    
    # 浏览节点
    print("\n3. 浏览节点类型...")
    all_nodes = cpg.get_all_nodes()
    type_count = {}
    
    for node in all_nodes:
        stmt_type = node.get_stmt_type()
        type_count[stmt_type] = type_count.get(stmt_type, 0) + 1
    
    print("\n节点类型分布:")
    for stmt_type, count in sorted(type_count.items(), key=lambda x: -x[1]):
        percentage = (count / len(all_nodes)) * 100
        print(f"  {stmt_type:30s}: {count:6d} ({percentage:5.2f}%)")
    
    # 构建 CCPG
    print("\n4. 构建 CCPG...")
    builder = CCPGBuilder(cpg)
    ccpg = builder.build()
    
    size = ccpg.size()
    print(f"✓ CCPG 构建完成")
    print(f"  - 线程创建点: {size[2]}")
    print(f"  - 共享变量数: {size[3]}")
    print(f"  - 同步原语数: {size[4]}")
    
    # 显示一些有趣的节点
    print("\n5. 并发相关节点:")
    
    thread_creations = ccpg.get_thread_creations()
    if thread_creations:
        print(f"\n  线程创建点 ({len(thread_creations)}):")
        for node in list(thread_creations)[:3]:
            print(f"    - {node.get_signature()[:70]}")
    
    mutexes = ccpg.get_mutexes()
    if mutexes:
        print(f"\n  互斥锁 ({len(mutexes)}):")
        for node in list(mutexes)[:3]:
            print(f"    - {node.get_signature()[:70]}")
    
    print("\n" + "=" * 70)
    print("示例完成！")
    print("=" * 70)


if __name__ == '__main__':
    main()
