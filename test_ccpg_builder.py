#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试CCPG Builder

验证从CPG构建CCPG的完整流程
"""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_ccpg_builder():
    """测试CCPG构建器"""
    from concord.parser import GremlinWebSocketLoader
    from concord.ccpg import CCPGBuilder
    
    print("=" * 70)
    print("  ConCord CCPG构建器测试")
    print("=" * 70)
    
    # 1. 连接到Gremlin Server
    print("\n1. 连接到Gremlin Server...")
    host = "211.71.15.47"
    port = 7687
    
    loader = GremlinWebSocketLoader(host=host, port=port)
    
    try:
        if not loader.test_connection():
            print("✗ 无法连接到Gremlin Server")
            print("请确保：")
            print("  1. Gremlin Server正在运行")
            print("  2. C2Graph已经生成CPG数据")
            return False
        
        print("✓ 连接成功")
        
        # 2. 加载CPG
        print("\n2. 加载CPG...")
        cpg = loader.load_cpg()
        print(f"✓ 加载完成: {cpg.size()[0]} 个节点, {cpg.size()[1]} 条边")
        
        if cpg.size()[0] == 0:
            print("✗ CPG中没有节点")
            return False
        
        # 3. 构建CCPG
        print("\n3. 构建CCPG...")
        builder = CCPGBuilder(cpg)
        ccpg = builder.build()
        
        # 4. 验证CCPG
        print("\n4. 验证CCPG...")
        events, threads, sync_objs, hb_edges = ccpg.size()
        
        print(f"✓ CCPG构建成功:")
        print(f"  - 事件数: {events}")
        print(f"  - 线程数: {threads}")
        print(f"  - 同步对象: {sync_objs}")
        print(f"  - HB边: {hb_edges}")
        
        # 5. 测试查询功能
        print("\n5. 测试查询功能...")
        
        # 5.1 查询特定类型的事件
        from concord.ccpg import EventType
        lock_events = ccpg.get_events_by_type(EventType.MUTEX_LOCK)
        print(f"  - Mutex Lock事件: {len(lock_events)}")
        
        unlock_events = ccpg.get_events_by_type(EventType.MUTEX_UNLOCK)
        print(f"  - Mutex Unlock事件: {len(unlock_events)}")
        
        # 5.2 查询线程
        main_thread = ccpg.get_main_thread()
        if main_thread:
            print(f"  - 主线程: {main_thread.id}, {len(main_thread.events)} 个事件")
        
        # 5.3 查询锁
        print(f"  - 锁对象: {len(ccpg.locks)}")
        for lock_name, lock in list(ccpg.locks.items())[:3]:
            print(f"    * {lock_name}: {len(lock.acquire_events)} acquires, {len(lock.release_events)} releases")
        
        # 6. 测试并发分析
        print("\n6. 测试并发分析...")
        
        # 6.1 检查HB关系
        if len(ccpg.events) >= 2:
            e1, e2 = ccpg.events[0], ccpg.events[1]
            if ccpg.happens_before(e1, e2):
                print(f"  ✓ HB关系测试: {e1.id} happens-before {e2.id}")
            else:
                print(f"  - {e1.id} 和 {e2.id} 没有HB关系")
        
        # 6.2 检查并发关系
        concurrent_pairs = 0
        for i, e1 in enumerate(ccpg.events[:10]):
            for e2 in ccpg.events[i+1:10]:
                if ccpg.may_happen_concurrently(e1, e2):
                    concurrent_pairs += 1
        print(f"  - 找到 {concurrent_pairs} 对可能并发的事件（前10个事件中）")
        
        # 7. 测试数据竞争检测
        print("\n7. 测试数据竞争检测...")
        races = ccpg.find_races()
        print(f"  - 发现 {len(races)} 个可能的数据竞争")
        
        if races:
            print("  数据竞争详情（前3个）:")
            for i, (e1, e2, var) in enumerate(races[:3], 1):
                print(f"    [{i}] 变量 '{var}' 的竞争:")
                print(f"        事件1: {e1.location}")
                print(f"        事件2: {e2.location}")
        
        # 8. 打印详细统计
        print("\n8. 详细统计信息...")
        stats = ccpg.get_statistics()
        print(f"  事件类型分布:")
        for event_type, count in sorted(stats['events']['by_type'].items(), 
                                       key=lambda x: x[1], reverse=True)[:5]:
            print(f"    {event_type:30s}: {count:4d}")
        
        print(f"\n  同步对象:")
        print(f"    锁: {stats['sync_objects']['locks']}")
        print(f"    信号量: {stats['sync_objects']['semaphores']}")
        print(f"    屏障: {stats['sync_objects']['barriers']}")
        print(f"    条件变量: {stats['sync_objects']['condition_variables']}")
        
        print("\n" + "=" * 70)
        print("✓✓✓ CCPG构建器测试成功！")
        print("=" * 70)
        
        return True
        
    except Exception as e:
        print(f"\n✗ 测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False
    
    finally:
        loader.close()


if __name__ == '__main__':
    success = test_ccpg_builder()
    sys.exit(0 if success else 1)

