#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Aget 并发分析脚本

流程:
  Gremlin(WebSocket) → 加载CPG → 构建CCPG → 基础数据竞争检测

用法:
  python -m concord.run_aget --host <HOST> --port <PORT>
  # 默认从环境变量 AGET_GREMLIN_HOST/AGET_GREMLIN_PORT 读取，否则使用 211.71.15.47:7687
"""

import os
import sys
import argparse
from typing import Tuple

# 允许作为模块运行
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from concord.parser.gremlin_ws_loader import GremlinWebSocketLoader
from concord.ccpg.ccpg_builder import CCPGBuilder


def print_race_results(ccpg) -> Tuple[int, int]:
    """运行基础数据竞争检测并打印结果，返回(事件数, 竞争数)。"""
    events_count = len(ccpg.get_all_events()) if hasattr(ccpg, 'get_all_events') else len(ccpg.events)

    races = []
    if hasattr(ccpg, 'find_races'):
        try:
            races = ccpg.find_races()
        except Exception as e:
            print(f"检测数据竞争时出错: {e}")
            races = []
    else:
        print("当前CCPG对象不支持 find_races()，请确认版本。")
        races = []

    print("\n================ 数据竞争检测结果 ================")
    if not races:
        print("未发现可能的数据竞争")
    else:
        print(f"发现 {len(races)} 处可能的数据竞争:")
        # 仅打印前若干项，避免过长输出
        for i, (e1, e2, var) in enumerate(races[:20], 1):
            try:
                loc1 = str(e1.location)
                loc2 = str(e2.location)
                t1 = e1.thread.id if e1.thread else "?"
                t2 = e2.thread.id if e2.thread else "?"
                print(f"[{i}] var={var} | {t1}@{loc1}  ||  {t2}@{loc2}")
            except Exception:
                print(f"[{i}] var={var} | <event print error>")
        if len(races) > 20:
            print(f"... 还有 {len(races) - 20} 条未显示")
    print("================================================\n")

    return (events_count, len(races))


def main():
    parser = argparse.ArgumentParser(description='Aget 并发分析 (WebSocket Gremlin)')
    parser.add_argument('--host', default=os.getenv('AGET_GREMLIN_HOST', '211.71.15.47'), help='Gremlin Server 主机')
    parser.add_argument('--port', type=int, default=int(os.getenv('AGET_GREMLIN_PORT', '7687')), help='Gremlin Server WebSocket端口')
    args = parser.parse_args()

    print("=" * 70)
    print("Aget 并发分析 (通过WebSocket加载CPG)")
    print("=" * 70)
    print(f"连接到: {args.host}:{args.port}")

    loader = GremlinWebSocketLoader(host=args.host, port=args.port)

    try:
        print("\n1) 测试连接...")
        if not loader.test_connection():
            print("✗ 无法连接到 Gremlin Server，请检查服务与网络")
            return 1
        print("✓ 连接成功")

        print("\n2) 查询数据库状态...")
        node_count = loader.get_node_count()
        edge_count = loader.get_edge_count()
        print(f"节点数: {node_count}")
        print(f"边数:   {edge_count}")
        if node_count == 0:
            print("⚠ 数据库中没有节点，请先用 C2Graph 生成并导入 Aget 的 CPG 数据")
            return 1

        print("\n3) 加载CPG...")
        cpg = loader.load_cpg()
        print(f"✓ CPG加载成功: {cpg.size()[0]} 节点, {cpg.size()[1]} 边")

        print("\n4) 构建CCPG...")
        builder = CCPGBuilder(cpg)
        ccpg = builder.build()
        print(f"✓ CCPG构建成功")

        print("\n5) 基础数据竞争检测...")
        events_cnt, races_cnt = print_race_results(ccpg)
        print(f"事件总数: {events_cnt}")
        print(f"可能的数据竞争数: {races_cnt}")

        print("\n完成。")
        return 0

    except Exception as e:
        print(f"\n✗ 分析失败: {e}")
        import traceback
        traceback.print_exc()
        return 1
    finally:
        loader.close()


if __name__ == '__main__':
    sys.exit(main())
