#!/usr/bin/env python3
"""
测试ConCord对CVE-2009-3547的检测能力

这个脚本会：
1. 连接到Gremlin Server加载CVE代码的CPG
2. 构建CCPG并打印各阶段的中间结果
3. 执行数据竞争检测
4. 分析每一步是否正确
"""

import sys
import os

# 添加项目路径
sys.path.insert(0, '/home/ConCord')

from concord.parser.gremlin_ws_loader import GremlinWebSocketLoader
from concord.ccpg.ccpg_builder import CCPGBuilder
from concord.cpg import CPG


def print_section(title):
    """打印分节标题"""
    print("\n" + "=" * 80)
    print(f"  {title}")
    print("=" * 80 + "\n")


def analyze_cpg(cpg: CPG):
    """分析CPG的基本信息"""
    print_section("Phase 0: CPG基本信息分析")
    
    node_count, edge_count = cpg.size()
    print(f"节点总数: {node_count}")
    print(f"边总数:   {edge_count}")
    
    # 统计节点类型
    print("\n节点类型统计:")
    type_stats = {}
    for node in cpg.get_all_nodes():
        stmt_type = node.stmt_type
        type_stats[stmt_type] = type_stats.get(stmt_type, 0) + 1
    
    for stmt_type, count in sorted(type_stats.items(), key=lambda x: -x[1]):
        print(f"  {stmt_type:30s}: {count:4d}")
    
    # 查找并发相关的API调用
    print("\n并发相关的函数调用:")
    concurrent_apis = [
        'pthread_create', 'pthread_join', 'pthread_mutex_lock', 
        'pthread_mutex_unlock', 'pthread_mutex_init'
    ]
    
    for node in cpg.get_all_nodes():
        signature = node.get_signature().lower()
        for api in concurrent_apis:
            if api in signature:
                print(f"  {api:25s}: {node.get_signature()}")
                print(f"    位置: {node.properties.get('belongFile', 'unknown')}:"
                      f"{node.properties.get('lineno', '?')}")
                break


def analyze_events(ccpg):
    """详细分析事件提取结果"""
    print_section("Phase 1: 事件提取详细分析")
    
    print(f"提取的事件总数: {len(ccpg.events)}\n")
    
    # 按类型统计事件
    from collections import defaultdict
    event_by_type = defaultdict(list)
    for event in ccpg.events:
        event_by_type[event.type].append(event)
    
    print("事件类型统计:")
    for event_type, events in sorted(event_by_type.items(), key=lambda x: x[0].value):
        print(f"  {event_type.value:25s}: {len(events):4d}")
    
    # 打印关键事件的详细信息
    print("\n关键并发事件详情:")
    important_types = ['THREAD_CREATE', 'LOCK_ACQUIRE', 'LOCK_RELEASE', 'MEMORY_READ', 'MEMORY_WRITE']
    
    for event_type_name in important_types:
        events = [e for e in ccpg.events if e.type.value == event_type_name.lower()]
        if events:
            print(f"\n  [{event_type_name}] - 共 {len(events)} 个:")
            for i, event in enumerate(events[:5], 1):  # 只显示前5个
                print(f"    {i}. Event ID: {event.id}")
                print(f"       位置: {event.location}")
                print(f"       目标: {event.target}")
                print(f"       签名: {event.node.get_signature()[:80]}")
            if len(events) > 5:
                print(f"    ... 还有 {len(events) - 5} 个事件")


def analyze_threads(ccpg):
    """详细分析线程识别结果"""
    print_section("Phase 2: 线程分析详细结果")
    
    print(f"识别的线程总数: {len(ccpg.threads)}\n")
    
    for thread in ccpg.threads:
        print(f"线程: {thread.id}")
        print(f"  是否为主线程: {thread.is_main_thread()}")
        print(f"  事件数量: {len(thread.events)}")
        
        if thread.fork_event:
            print(f"  创建点: {thread.fork_event.location}")
        if thread.join_event:
            print(f"  汇合点: {thread.join_event.location}")
        if thread.parent:
            print(f"  父线程: {thread.parent.id}")
        if thread.children:
            print(f"  子线程: {[c.id for c in thread.children]}")
        
        # 显示线程的关键事件
        if thread.events:
            print(f"  前5个事件:")
            for i, event in enumerate(thread.events[:5], 1):
                print(f"    {i}. {event.type.value:20s} @ {event.location}")
        
        print()


def analyze_locksets(ccpg):
    """详细分析锁集"""
    print_section("Phase 3: 锁集分析详细结果")
    
    print(f"识别的锁总数: {len(ccpg.locks)}\n")
    
    for lock_name, lock in ccpg.locks.items():
        print(f"锁: {lock_name}")
        print(f"  ID: {lock.id}")
        print(f"  获取操作数: {len(lock.acquire_events)}")
        print(f"  释放操作数: {len(lock.release_events)}")
        
        if lock.acquire_events:
            print(f"  获取位置:")
            for acq in lock.acquire_events[:3]:
                print(f"    - {acq.location} (线程: {acq.thread.id if acq.thread else 'unknown'})")
        
        if lock.release_events:
            print(f"  释放位置:")
            for rel in lock.release_events[:3]:
                print(f"    - {rel.location} (线程: {rel.thread.id if rel.thread else 'unknown'})")
        
        print()
    
    # 分析事件的锁集
    print("事件锁集采样（前10个有锁集的事件）:")
    count = 0
    for event in ccpg.events:
        if event.lockset and count < 10:
            print(f"  Event {event.id} @ {event.location}")
            print(f"    持有的锁: {event.lockset}")
            count += 1


def analyze_hb_graph(ccpg):
    """详细分析Happens-Before图"""
    print_section("Phase 4: Happens-Before图分析")
    
    # 统计HB边的数量
    total_hb_edges = sum(len(successors) for successors in ccpg.hb_graph.values())
    print(f"Happens-Before边总数: {total_hb_edges}\n")
    
    # 统计不同类型的HB关系
    print("HB边类型分布（采样）:")
    program_order = 0
    fork_join = 0
    lock_sync = 0
    
    for event, successors in list(ccpg.hb_graph.items())[:100]:  # 采样前100个
        for succ in successors:
            if event.thread == succ.thread:
                program_order += 1
            elif event.type.value in ['thread_create', 'thread_join']:
                fork_join += 1
            elif event.type.value in ['lock_release'] and succ.type.value in ['lock_acquire']:
                lock_sync += 1
    
    print(f"  程序顺序边（同线程）: ~{program_order}")
    print(f"  Fork/Join边:         ~{fork_join}")
    print(f"  Lock同步边:          ~{lock_sync}")
    
    # 显示一些HB边的例子
    print("\nHB边示例（前5条）:")
    count = 0
    for event, successors in ccpg.hb_graph.items():
        if count >= 5:
            break
        for succ in list(successors)[:1]:  # 每个事件只显示一个后继
            print(f"  {event.id} ({event.type.value}) --> {succ.id} ({succ.type.value})")
            print(f"    {event.location} --> {succ.location}")
            count += 1


def analyze_concurrent_pairs(ccpg):
    """分析并发事件对"""
    print_section("Phase 5: 并发事件对分析")
    
    # 获取所有可能并发的事件对
    print("正在计算并发事件对...")
    concurrent_pairs = ccpg.get_concurrent_event_pairs()
    
    print(f"可能并发的事件对总数: {len(concurrent_pairs)}\n")
    
    # 统计不同类型的并发事件对
    from collections import defaultdict
    pair_type_stats = defaultdict(int)
    
    for e1, e2 in concurrent_pairs:
        pair_type = f"{e1.type.value} <-> {e2.type.value}"
        pair_type_stats[pair_type] += 1
    
    print("并发事件对类型统计（前20种）:")
    for pair_type, count in sorted(pair_type_stats.items(), key=lambda x: -x[1])[:20]:
        print(f"  {pair_type:50s}: {count:4d}")


def analyze_data_races(ccpg):
    """执行并分析数据竞争检测"""
    print_section("Phase 6: 数据竞争检测")
    
    print("正在执行数据竞争检测...\n")
    
    try:
        races = ccpg.find_races()
        
        print(f"✓ 检测到 {len(races)} 处可能的数据竞争\n")
        
        if races:
            print("数据竞争详情:")
            for i, (e1, e2, var) in enumerate(races[:10], 1):
                print(f"\n[{i}] 变量: {var}")
                print(f"  事件1: {e1.id} ({e1.type.value})")
                print(f"    线程: {e1.thread.id if e1.thread else 'unknown'}")
                print(f"    位置: {e1.location}")
                print(f"    锁集: {e1.lockset if e1.lockset else '{}'}")
                print(f"    签名: {e1.node.get_signature()[:100]}")
                
                print(f"  事件2: {e2.id} ({e2.type.value})")
                print(f"    线程: {e2.thread.id if e2.thread else 'unknown'}")
                print(f"    位置: {e2.location}")
                print(f"    锁集: {e2.lockset if e2.lockset else '{}'}")
                print(f"    签名: {e2.node.get_signature()[:100]}")
            
            if len(races) > 10:
                print(f"\n... 还有 {len(races) - 10} 处数据竞争未显示")
        else:
            print("⚠ 未检测到数据竞争")
        
        return races
        
    except Exception as e:
        print(f"✗ 数据竞争检测失败: {e}")
        import traceback
        traceback.print_exc()
        return []


def verify_cve_detection(races):
    """验证是否检测到CVE-2009-3547的数据竞争"""
    print_section("验证: CVE-2009-3547检测结果")
    
    print("CVE-2009-3547预期数据竞争:")
    print("  - 两个线程并发访问 g_inode->i_pipe")
    print("  - pipe_write_open_mock() 读取 i_pipe")
    print("  - involve_mock() 写入 i_pipe = NULL")
    print()
    
    # 检查是否检测到了i_pipe相关的竞争
    found_ipipe_race = False
    
    for e1, e2, var in races:
        if 'i_pipe' in var.lower() or 'ipipe' in var.lower():
            found_ipipe_race = True
            print(f"✓ 找到与i_pipe相关的数据竞争:")
            print(f"  变量: {var}")
            print(f"  位置1: {e1.location}")
            print(f"  位置2: {e2.location}")
            break
    
    if found_ipipe_race:
        print("\n结论: ✓ 成功检测到CVE-2009-3547的数据竞争!")
        return True
    else:
        print("\n结论: ✗ 未能检测到CVE-2009-3547的数据竞争")
        print("\n可能的原因:")
        print("  1. CPG中没有包含相关的代码路径")
        print("  2. 事件提取器未能识别i_pipe的访问")
        print("  3. 线程分析器未能正确识别两个并发线程")
        print("  4. 变量名提取不准确")
        return False


def main():
    """主测试流程"""
    print_section("ConCord准确性测试 - CVE-2009-3547")
    
    # 配置
    host = os.getenv('CONCORD_WS_HOST', '211.71.15.47')
    port = int(os.getenv('CONCORD_WS_PORT', '7687'))
    
    print(f"Gremlin Server: {host}:{port}")
    print(f"测试用例: CVE-2009-3547 (数据竞争)")
    
    # Step 1: 连接并加载CPG
    loader = GremlinWebSocketLoader(host=host, port=port)
    
    try:
        print("\n[Step 1] 连接到Gremlin Server...")
        if not loader.test_connection():
            print("✗ 无法连接到Gremlin Server")
            print("\n提示: 请确保:")
            print("  1. C2Graph已经生成了CVE-2009-3547.c的CPG")
            print("  2. Gremlin Server正在运行并监听7687端口")
            return 1
        
        print("✓ 连接成功")
        
        # Step 2: 加载CPG
        print("\n[Step 2] 加载CPG...")
        cpg = loader.load_cpg()
        print(f"✓ CPG加载成功")
        
        # Step 3: 分析CPG
        analyze_cpg(cpg)
        
        # Step 4: 构建CCPG
        print_section("开始构建CCPG")
        builder = CCPGBuilder(cpg)
        ccpg = builder.build()
        print("✓ CCPG构建完成")
        
        # Step 5: 详细分析各阶段结果
        analyze_events(ccpg)
        analyze_threads(ccpg)
        analyze_locksets(ccpg)
        analyze_hb_graph(ccpg)
        analyze_concurrent_pairs(ccpg)
        
        # Step 6: 数据竞争检测
        races = analyze_data_races(ccpg)
        
        # Step 7: 验证结果
        success = verify_cve_detection(races)
        
        # 总结
        print_section("测试总结")
        print(f"CPG节点数: {cpg.size()[0]}")
        print(f"提取事件数: {len(ccpg.events)}")
        print(f"识别线程数: {len(ccpg.threads)}")
        print(f"识别锁数: {len(ccpg.locks)}")
        print(f"HB边数: {sum(len(s) for s in ccpg.hb_graph.values())}")
        print(f"检测到的数据竞争: {len(races)}")
        print(f"\n最终结果: {'✓ 成功' if success else '✗ 失败'}")
        
        return 0 if success else 1
        
    except Exception as e:
        print(f"\n✗ 测试失败: {e}")
        import traceback
        traceback.print_exc()
        return 1
    
    finally:
        loader.close()


if __name__ == '__main__':
    sys.exit(main())

