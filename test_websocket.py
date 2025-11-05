#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试WebSocket连接并加载CPG

验证能否通过WebSocket从Gremlin Server读取C2Graph生成的CPG数据
"""

import sys
import os

# 添加项目路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from concord.parser import GremlinWebSocketLoader
from concord.ccpg import CCPGBuilder


def main():
    print("=" * 70)
    print("  测试WebSocket连接和CPG加载")
    print("=" * 70)
    
    # 配置
    host = "211.71.15.47"
    port = 7687
    
    print(f"\n连接到: {host}:{port}")
    
    # 创建加载器
    loader = GremlinWebSocketLoader(host=host, port=port)
    
    try:
        # 测试连接
        print("\n1. 测试连接...")
        if loader.test_connection():
            print("   ✓ 连接成功")
        else:
            print("   ✗ 连接失败")
            return False
        
        # 获取数据统计
        print("\n2. 查询数据库状态...")
        node_count = loader.get_node_count()
        edge_count = loader.get_edge_count()
        print(f"   节点数: {node_count}")
        print(f"   边数: {edge_count}")
        
        if node_count == 0:
            print("\n   警告: 数据库中没有节点")
            print("   请确保C2Graph已经成功运行")
            return False
        
        # 加载CPG
        print("\n3. 加载CPG...")
        cpg = loader.load_cpg()
        
        print(f"\n   ✓ CPG加载成功")
        print(f"   节点数: {cpg.size()[0]}")
        print(f"   边数: {cpg.size()[1]}")
        
        # 显示节点类型分布
        print("\n4. 节点类型分布:")
        all_nodes = cpg.get_all_nodes()
        type_count = {}
        for node in all_nodes:
            stmt_type = node.get_stmt_type()
            type_count[stmt_type] = type_count.get(stmt_type, 0) + 1
        
        for stmt_type, count in sorted(type_count.items(), key=lambda x: -x[1]):
            print(f"   {stmt_type:30s}: {count:4d}")
        
        # 显示一些样本节点
        print("\n5. 样本节点 (前5个):")
        for i, node in enumerate(list(all_nodes)[:5], 1):
            sig = node.get_signature()
            print(f"   [{i}] {node.get_stmt_type()}")
            print(f"       {sig[:70]}")
            if len(sig) > 70:
                print(f"       ...")
        
        # 构建CCPG
        print("\n6. 构建CCPG...")
        builder = CCPGBuilder(cpg)
        ccpg = builder.build()
        
        size_info = ccpg.size()
        print(f"   ✓ CCPG构建完成")
        print(f"   线程创建点: {size_info[2]}")
        print(f"   共享变量数: {size_info[3]}")
        print(f"   同步原语数: {size_info[4]}")
        
        # 显示并发信息
        print("\n7. 并发特性分析:")
        
        thread_creations = ccpg.get_thread_creations()
        if thread_creations:
            print(f"\n   线程创建点 ({len(thread_creations)}):")
            for i, node in enumerate(list(thread_creations)[:3], 1):
                print(f"   [{i}] {node.get_signature()[:70]}")
        else:
            print("\n   未发现线程创建点")
        
        mutexes = ccpg.get_mutexes()
        if mutexes:
            print(f"\n   互斥锁操作 ({len(mutexes)}):")
            for i, node in enumerate(list(mutexes)[:3], 1):
                print(f"   [{i}] {node.get_signature()[:70]}")
        else:
            print("\n   未发现互斥锁操作")
        
        shared_vars = ccpg.get_shared_variables()
        if shared_vars:
            print(f"\n   共享变量 ({len(shared_vars)}):")
            for i, (var_name, access_nodes) in enumerate(list(shared_vars.items())[:3], 1):
                print(f"   [{i}] {var_name[:70]} (访问点: {len(access_nodes)})")
        else:
            print("\n   未发现共享变量")
        
        print("\n" + "=" * 70)
        print("  ✓✓✓ 测试成功！完整流程验证通过！")
        print("=" * 70)
        print("\n完整流程:")
        print("  C源码 → C2Graph → Gremlin Server (WebSocket) → ConCord → 并发分析")
        print("\n已验证:")
        print("  ✓ C2Graph生成CPG (7687端口/WebSocket)")
        print("  ✓ ConCord通过WebSocket读取CPG")
        print("  ✓ CCPG构建成功")
        print("  ✓ 并发特性识别")
        print("=" * 70 + "\n")
        
        return True
        
    except Exception as e:
        print(f"\n✗ 测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False
    
    finally:
        # 关闭连接
        loader.close()


if __name__ == '__main__':
    success = main()
    sys.exit(0 if success else 1)

