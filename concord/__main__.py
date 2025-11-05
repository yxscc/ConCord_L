"""
ConCord 主入口

支持两种模式：
1) test: 通过 HTTP(8182) 测 Gremlin 连接与CPG加载（兼容旧脚本）
2) analyze: 通过 WebSocket(7687) 加载CPG → 构建CCPG → 基础数据竞争检测
"""

import sys
import os
import argparse

from concord.test_gremlin import main as test_main
from concord.parser.gremlin_ws_loader import GremlinWebSocketLoader
from concord.ccpg.ccpg_builder import CCPGBuilder


def run_analyze(host: str, port: int) -> int:
    print("=" * 70)
    print("ConCord 分析 (WebSocket)")
    print("=" * 70)
    print(f"连接到: {host}:{port}")

    loader = GremlinWebSocketLoader(host=host, port=port)
    try:
        print("\n1) 测试连接...")
        if not loader.test_connection():
            print("✗ 无法连接到 Gremlin Server")
            return 1
        print("✓ 连接成功")

        print("\n2) 查询数据库状态...")
        node_count = loader.get_node_count()
        edge_count = loader.get_edge_count()
        print(f"节点数: {node_count}")
        print(f"边数:   {edge_count}")
        if node_count == 0:
            print("⚠ 数据库为空，请先用 C2Graph 生成CPG")
            return 1

        print("\n3) 加载CPG...")
        cpg = loader.load_cpg()
        print(f"✓ CPG加载成功: {cpg.size()[0]} 节点, {cpg.size()[1]} 边")

        print("\n4) 构建CCPG...")
        builder = CCPGBuilder(cpg)
        ccpg = builder.build()
        print("✓ CCPG构建成功")

        # 基础数据竞争检测
        print("\n5) 数据竞争检测...")
        races = []
        try:
            races = ccpg.find_races()
        except Exception as e:
            print(f"执行 find_races() 失败: {e}")
            races = []

        if not races:
            print("未发现可能的数据竞争")
        else:
            print(f"发现 {len(races)} 处可能的数据竞争 (前20条)：")
            for i, (e1, e2, var) in enumerate(races[:20], 1):
                t1 = e1.thread.id if e1.thread else "?"
                t2 = e2.thread.id if e2.thread else "?"
                print(f"[{i}] var={var} | {t1}@{e1.location}  ||  {t2}@{e2.location}")
            if len(races) > 20:
                print(f"... 还有 {len(races) - 20} 条未显示")

        print("\n完成。")
        return 0

    except Exception as e:
        print(f"\n✗ 分析失败: {e}")
        import traceback
        traceback.print_exc()
        return 1
    finally:
        loader.close()


def main():
    parser = argparse.ArgumentParser(description='ConCord 主入口')
    subparsers = parser.add_subparsers(dest='command')

    # 兼容旧的 test（HTTP 8182）
    test_parser = subparsers.add_parser('test', help='通过HTTP(8182)测试Gremlin与CPG加载')
    test_parser.add_argument('host', nargs='?', default='211.71.15.47')
    test_parser.add_argument('port', nargs='?', type=int, default=8182)

    # 新的 analyze（WebSocket 7687）
    analyze_parser = subparsers.add_parser('analyze', help='通过WebSocket(7687)执行完整分析与数据竞争检测')
    analyze_parser.add_argument('--host', default=os.getenv('CONCORD_WS_HOST', '211.71.15.47'))
    analyze_parser.add_argument('--port', type=int, default=int(os.getenv('CONCORD_WS_PORT', '7687')))

    args = parser.parse_args()

    if args.command == 'test':
        # 将参数转交给旧测试入口
        sys.argv = ['concord.test_gremlin', args.host, str(args.port)]
        return test_main()
    elif args.command == 'analyze':
        return run_analyze(args.host, args.port)
    else:
        parser.print_help()
        return 1


if __name__ == '__main__':
    sys.exit(main())
