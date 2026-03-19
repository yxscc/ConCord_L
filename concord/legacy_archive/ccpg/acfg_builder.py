"""
ACFG (Augmented Concurrency Flow Graph) 构建器

负责在CCPG上识别并创建ACFG的特定语义边：
- Spawn-Edge: 识别异步任务派发，连接任务提交点和任务执行入口。
- Sync-Barrier-Edge: 识别同步等待点，连接等待函数和被等待任务的终点。
"""

import re
from typing import Dict, Optional

from concord.cpg import CPG, Node
from .ccpg import CCPG
from .event import Event, EventType
from .thread import Thread


class ACFGBuilder:
    """
    ACFG构建器
    
    分析事件流，识别异步API调用，并创建ACFG边。
    """
    
    def __init__(self, ccpg: CCPG):
        self.ccpg = ccpg
        self.cpg = ccpg.cpg
        
        # 定义需要识别的异步API - 切换为 pthread 模型
        self.async_spawn_apis = {
            "pthread_create",
            "kthread_create",
            "kthread_run"
        }
        
        self.sync_barrier_apis = {
            "pthread_join"
        }
        
        # 内部缓存
        self.func_name_to_node_map: Dict[str, Node] = {}

    def build(self):
        """
        在CCPG上构建ACFG边
        """
        print("  开始构建ACFG边 (pthread 模型)...")
        
        # 1. 预处理：建立映射关系
        self._prepare_maps()
        
        # 2. 构建边
        spawn_edge_count = self._build_spawn_edges()
        barrier_edge_count = self._build_sync_barrier_edges()
        
        print(f"  ACFG边构建完成。创建了 {spawn_edge_count} 条 Spawn-Edge 和 {barrier_edge_count} 条 Sync-Barrier-Edge。")

    def _prepare_maps(self):
        """
        预处理CPG，建立函数名 -> 函数定义节点的映射
        """
        for func_node in self.cpg.get_function_nodes():
            func_name = func_node.properties.get("name")
            if func_name:
                self.func_name_to_node_map[func_name] = func_node
        
        print(f"    建立了 {len(self.func_name_to_node_map)} 个函数名到节点的映射。")

    def _build_spawn_edges(self) -> int:
        """
        构建Spawn-Edge
        遍历所有CALL事件，查找异步派发API，并连接到回调函数入口。
        """
        count = 0
        # 我们需要从 CPG 节点来识别调用，因为事件提取可能不完整或不包含所需信息
        call_nodes = self.cpg.get_nodes_by_type("CallExpression")
        
        for call_node in call_nodes:
            callee_name = call_node.properties.get("callee_name")
            
            if callee_name not in self.async_spawn_apis:
                continue
            
            # 从参数中解析线程函数名 (pthread_create 的第3个参数)
            thread_func_name = self._extract_thread_func_from_args(call_node)
            if not thread_func_name:
                continue
            
            # 找到回调函数的入口节点
            worker_func_node = self.func_name_to_node_map.get(thread_func_name)
            if not worker_func_node:
                continue
                
            # 获取调用点对应的事件 (如果存在)
            call_event = self.ccpg.get_event_by_node_id(call_node.id)
            if not call_event:
                # 如果没有提取出相应的事件，我们无法创建边，这是一个警告
                print(f"  警告: 找到了 pthread_create 调用在 {call_node.get_file_name()}:{call_node.get_line_number()}, 但没有找到对应的 Event 对象。")
                continue

            # 创建 Spawn-Edge
            # Spawn-Edge 连接的是两个事件
            # 我们需要找到 worker_func_node 对应的入口事件
            # 简化：暂时直接连接 CPG 节点，后续在 HB-Builder 中处理
            # 修正：直接在 CPG 层面添加 Spawn-Edge
            self.cpg.add_edge_by_nodes(call_node, worker_func_node, edge_type=EventType.SPAWN)
            count += 1
            print(f"    [ACFG] Spawn-Edge: {call_node.get_line_number()} -> {worker_func_node.properties.get('name')}")

        return count

    def _extract_thread_func_from_args(self, call_node: Node) -> Optional[str]:
        """
        从 pthread_create 的参数列表中提取线程函数的名称。
        """
        args = call_node.properties.get("arguments", [])
        if len(args) > 2:
            # pthread_create 的第三个参数是函数指针
            # 简化版：假设它直接以字符串形式存在
            arg = args[2].strip()
            if arg.startswith('&'):
                return arg[1:]
            return arg
        return None

    def _build_sync_barrier_edges(self) -> int:
        """
        构建Sync-Barrier-Edge (pthread_join)
        连接 pthread_join 事件和被等待线程的最后一个事件。
        """
        count = 0
        join_events = self.ccpg.get_events_by_type(EventType.THREAD_JOIN)
        
        # 为了查找线程对象，我们需要一个从线程标识符(如'tid')到线程对象的映射
        # 这个映射需要通过THREAD_CREATE事件来构建
        tid_to_thread_map = self._build_tid_to_thread_map()
        
        for join_event in join_events:
            # join_event.target 现在包含了线程标识符, e.g., 'tid'
            target_tid = join_event.target
            if not target_tid:
                continue
            
            # 从映射中找到被join的线程对象
            joined_thread = tid_to_thread_map.get(target_tid)
            if not joined_thread:
                continue

            # 找到该线程的最后一个事件
            last_event_in_thread = joined_thread.get_last_event()
            if not last_event_in_thread:
                continue
            
            # 在 CPG 层面添加 Sync-Barrier-Edge
            # 从 join 调用节点 -> 被join线程的最后一个节点的 CPG 节点
            self.cpg.add_edge_by_nodes(
                join_event.node, 
                last_event_in_thread.node, 
                edge_type=EventType.SYNC_BARRIER
            )
            count += 1
            print(f"    [ACFG] Sync-Barrier-Edge: {join_event.location} -> {last_event_in_thread.location}")

        return count

    def _build_tid_to_thread_map(self) -> Dict[str, Thread]:
        """
        构建一个从线程标识符（pthread_t变量名）到Thread对象的映射。
        """
        tid_map = {}
        create_events = self.ccpg.get_events_by_type(EventType.THREAD_CREATE)
        
        for create_event in create_events:
            # pthread_create(&tid, ...) -> 第一个参数是线程标识符
            tid_name = self._extract_first_arg_from_create(create_event.node)
            
            # create_event.metadata 应该包含它创建的子线程对象
            # 这是在 ImprovedThreadAnalyzer 中设置的
            child_thread = create_event.metadata.get('child_thread')
            
            if tid_name and child_thread:
                tid_map[tid_name] = child_thread
        
        return tid_map

    def _extract_first_arg_from_create(self, call_node: Node) -> Optional[str]:
        """从 pthread_create 的参数列表中提取第一个参数（线程标识符）的名称。"""
        args = call_node.properties.get("arguments", [])
        if len(args) > 0:
            arg = args[0].strip()
            # CPG中可能表示为 '&tid'
            if arg.startswith('&'):
                return arg[1:]
            return arg
        return None
