#!/usr/bin/env python3
"""
测试 Gremlin Server 连接和 CPG 加载

使用方法:
    python -m concord.test_gremlin [host] [port]
    python -m concord.test_gremlin localhost 8182
"""

import sys
import argparse
from concord.parser import GremlinLoader


def test_gremlin_connection(host: str = "211.71.15.48", port: int = 8182):
    """测试 Gremlin Server 连接"""
    print(f"\n{'='*60}")
    print("测试 Gremlin Server 连接")
    print(f"{'='*60}")
    print(f"主机: {host}")
    print(f"端口: {port}")
    print()
    
    # 创建 Gremlin 加载器
    loader = GremlinLoader(host=host, port=port)
    
    # 测试连接
    print("1. 测试连接...")
    if not loader.test_connection():
        print("✗ 连接失败！请检查：")
        print("  - Gremlin Server 是否正在运行")
        print("  - 主机和端口是否正确")
        print("  - 防火墙是否允许连接")
        return False
    print("✓ 连接成功")
    
    # 获取统计信息
    print("\n2. 获取 CPG 统计信息...")
    try:
        node_count = loader.get_node_count()
        edge_count = loader.get_edge_count()
        print(f"✓ 节点数量: {node_count}")
        print(f"✓ 边数量: {edge_count}")
        
        if node_count == 0:
            print("\n⚠ 警告: 图中没有节点！")
            print("  请确保 C2Graph 已经生成 CPG 数据")
            return False
    except Exception as e:
        print(f"✗ 获取统计信息失败: {e}")
        return False
    
    # 测试加载 CPG
    print("\n3. 加载 CPG...")
    try:
        cpg = loader.load_cpg()
        print(f"✓ CPG 加载成功")
        print(f"  - 节点数: {cpg.size()[0]}")
        print(f"  - 边数: {cpg.size()[1]}")
        
        # 显示一些统计信息
        print("\n4. CPG 统计信息:")
        all_nodes = cpg.get_all_nodes()
        
        # 统计节点类型
        type_count = {}
        for node in all_nodes:
            stmt_type = node.get_stmt_type()
            type_count[stmt_type] = type_count.get(stmt_type, 0) + 1
        
        print(f"  节点类型统计:")
        for stmt_type, count in sorted(type_count.items(), key=lambda x: -x[1])[:10]:
            print(f"    - {stmt_type}: {count}")
        
        # 统计函数节点
        function_nodes = cpg.get_function_nodes()
        print(f"  函数节点数: {len(function_nodes)}")
        
        if function_nodes:
            print(f"  示例函数:")
            for i, func in enumerate(list(function_nodes)[:5]):
                print(f"    - {func.get_signature()[:60]}")
        
    except Exception as e:
        print(f"✗ CPG 加载失败: {e}")
        import traceback
        traceback.print_exc()
        return False
    
    # 说明：旧版 CCPG 构建管线已归档/移除（仓库不再提供 `concord/ccpg`）。
    # 当前 v2 token DSL 的分析入口在 `concord/main.py`，自检脚本保持最小化：
    # - 只验证 Gremlin 可连通
    # - 只验证 CPG 可加载且有节点/边
    
    print(f"\n{'='*60}")
    print("✓ 所有测试通过！")
    print(f"{'='*60}\n")
    
    return True


def main():
    parser = argparse.ArgumentParser(description='测试 Gremlin Server 连接和 CPG 加载')
    parser.add_argument('host', nargs='?', default='211.71.15.47', help='Gremlin Server 主机')
    parser.add_argument('port', type=int, nargs='?', default=8182, help='Gremlin Server 端口')
    
    args = parser.parse_args()
    
    success = test_gremlin_connection(args.host, args.port)
    sys.exit(0 if success else 1)


if __name__ == '__main__':
    main()
