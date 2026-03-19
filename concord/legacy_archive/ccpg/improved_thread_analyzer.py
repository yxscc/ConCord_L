"""
改进的线程分析器

核心改进：
1. 准确识别线程入口函数
2. 使用CFG遍历找到线程执行范围
3. 正确分配事件到线程
4. 构建准确的线程创建树
"""

from typing import List, Set, Dict, Optional, Tuple
from collections import defaultdict, deque
import json
from dataclasses import replace
import re

from concord.cpg import CPG, Node
from .event import Event, EventType, Location
from .thread import Thread


class ImprovedThreadAnalyzer:
    """改进的线程分析器
    
    关键改进：
    1. 基于CFG的线程边界识别
    2. 准确的事件分配
    3. 完整的线程创建树构建
    """
    
    def __init__(self, cpg: CPG, events: List[Event], ccpg=None):
        self.cpg = cpg
        self.events = events
        self.threads: List[Thread] = []
        self.threads_by_id: Dict[str, Thread] = {}
        self.ccpg = ccpg  # 可选：用于在多线程场景下克隆事件并加入CCPG
        
        # 辅助映射
        self.node_to_events: Dict[Node, List[Event]] = defaultdict(list)
        self.thread_entry_nodes: Dict[Thread, Node] = {}
    
    def analyze(self) -> List[Thread]:
        """执行线程分析（改进版）"""
        print("\n[Phase 3/6] 线程分析与事件归属（增强版）")
        print("-" * 70)
        
        # 1. 创建主线程
        main_thread = self._create_main_thread()
        self.threads.append(main_thread)
        self.threads_by_id[main_thread.id] = main_thread
        self.ccpg.add_thread(main_thread)
        print(f"  ✓ 创建主线程: {main_thread.id}")
        
        # 2. 从事件识别异步任务启动点
        self._create_async_tasks(main_thread)
        
        # 3. 将事件分配到线程（改进版：基于CFG）
        self._assign_events_to_threads_improved()
        
        # 4. 显示线程分析结果
        print("\n线程分析结果:")
        for thread in self.threads:
            entry_sig = "N/A"
            if thread.entry_function:
                entry_sig = thread.entry_function.get_signature()
            
            parent_id = thread.parent.id if thread.parent else "None"
            print(f"  - 线程: {thread.id}, "
                  f"入口: {entry_sig[:40]}, "
                  f"父线程: {parent_id}, "
                  f"事件数: {len(thread.events)}")

        return self.threads
    
    def _create_async_tasks(self, main_thread: Thread):
        """从 thread_create 和 work_queue 事件识别子线程/异步任务"""
        
        # --- 处理 pthread_create ---
        create_events = [e for e in self.events if e.type == EventType.THREAD_CREATE]
        print(f"  发现 {len(create_events)} 个 pthread_create 调用")
        
        for i, create_event in enumerate(create_events):
            thread_id = f"thread_{self.ccpg.get_thread_count() + 1}"
            child_thread = self._create_thread_from_fork_improved(create_event, main_thread, thread_id)
            
            if child_thread:
                self.threads.append(child_thread)
                self.threads_by_id[child_thread.id] = child_thread
                self.ccpg.add_thread(child_thread)
                print(f"  ✓ 创建 PThread 线程: {child_thread.id}")
                if child_thread.entry_function:
                    print(f"    入口函数: {child_thread.entry_function.get_signature()[:50]}")
        
        # --- 处理 queue_work ---
        queue_events = [e for e in self.events if e.type == EventType.WORK_QUEUE]
        print(f"  发现 {len(queue_events)} 个 queue_work 调用")
        
        for queue_event in queue_events:
            work_struct_target = queue_event.target
            if not work_struct_target:
                continue

            # 找到对应的 INIT_WORK 来获取工作函数
            work_func_name = self._find_work_function(work_struct_target)
            if not work_func_name:
                print(f"    警告: 无法为 {work_struct_target} 找到对应的 INIT_WORK 和工作函数")
                continue
            
            # 查找工作函数节点
            entry_func_node = self._find_function_node_by_name(work_func_name)
            if not entry_func_node:
                print(f"    警告: 无法在 CPG 中找到函数 '{work_func_name}' 的定义")
                continue
            
            # 创建 Spawn-Edge
            print(f"    [ACFG] 创建 WorkQueue Spawn-Edge: {queue_event.location} -> {work_func_name}")
            self.cpg.add_edge_by_nodes(
                queue_event.node,
                entry_func_node,
                edge_type=EventType.SPAWN
            )

            # 同样为其创建一个虚拟线程，以隔离其执行路径
            thread_id = f"work_thread_{self.ccpg.get_thread_count() + 1}"
            work_thread = Thread(thread_id)
            work_thread.context = "Worker"
            work_thread.parent = main_thread # 简化归属
            work_thread.fork_event = queue_event
            work_thread.entry_function = entry_func_node
            main_thread.children.add(work_thread)
            
            self.threads.append(work_thread)
            self.threads_by_id[work_thread.id] = work_thread
            self.ccpg.add_thread(work_thread)
            print(f"  ✓ 创建虚拟 WorkQueue 线程: {work_thread.id} (入口: {work_func_name})")
    
    def _find_work_function(self, work_struct_target: str) -> Optional[str]:
        """
        遍历所有 WORK_INIT 事件，查找初始化特定 work_struct 的事件，并返回其工作函数名。
        """
        init_events = [e for e in self.events if e.type == EventType.WORK_INIT]
        for event in init_events:
            if event.target == work_struct_target:
                # INIT_WORK 的工作函数是第二个参数。我们需要一个更通用的参数提取器。
                # 暂时依赖于事件提取器已经将函数名放入了某个元数据中，或直接从node解析。
                # _extract_second_arg 不在这里，在 event_extractor 中。
                # 我们需要从 event.node.get_signature() 中解析。
                signature = event.node.get_signature()
                match = re.search(r'\(([^,]+),\s*([^,)]+)', signature)
                if match:
                    return match.group(2).strip()
        return None

    def _find_function_node_by_name(self, func_name: str) -> Optional[Node]:
        """
        在CPG中根据函数名查找函数定义节点。
        """
        print(f"    查找线程函数: {func_name}")
        for node in self.cpg.get_all_nodes():
            signature = node.get_signature()
            json_str = node.properties.get('json', '')
            if json_str:
                try:
                    json_data = json.loads(json_str)
                    if json_data.get('_type') == 'FunctionDef':
                        node_func_name = json_data.get('func', {}).get('id', '')
                        if node_func_name == func_name:
                            print(f"      ✓ 找到函数定义 (精确匹配): {signature[:50]}")
                            return node
                except:
                    pass
        return None

    def _create_main_thread(self) -> Thread:
        """创建主线程"""
        main_thread = Thread("main")
        main_thread.set_main_thread(True)
        main_thread.context = "Any"
        
        # 查找main函数
        main_func = self._find_main_function()
        if main_func:
            main_thread.entry_function = main_func
            main_thread.functions.add(main_func)
            self.thread_entry_nodes[main_thread] = main_func
            print(f"    找到main函数: {main_func.get_signature()[:50]}")
        
        return main_thread
    
    def _find_main_function(self) -> Optional[Node]:
        """查找main函数"""
        for node in self.cpg.get_all_nodes():
            signature = node.get_signature()
            
            # 检查是否为main函数定义
            if signature.strip().startswith('main(') or signature.strip() == 'main()':
                return node
        
        return None
    
    def _create_thread_from_fork_improved(self, fork_event: Event, parent: Thread, 
                                         thread_id: str) -> Optional[Thread]:
        """从fork事件创建线程（改进版）"""
        thread = Thread(thread_id)
        thread.context = "Worker"
        thread.parent = parent
        thread.fork_event = fork_event
        parent.children.add(thread)
        
        # 查找线程入口函数（改进版）
        entry_func = self._find_function_node_by_name(fork_event.target)
        if entry_func:
            thread.entry_function = entry_func
            thread.functions.add(entry_func)
            
            # --- FIX STARTS HERE ---
            # 在这里直接构建 Spawn-Edge，因为它拥有所有需要的信息
            print(f"    [ACFG] 创建 Spawn-Edge: {fork_event.location} -> {entry_func.get_signature()}")
            self.cpg.add_edge_by_nodes(
                fork_event.node, 
                entry_func, 
                edge_type=EventType.SPAWN # 使用正确的枚举类型
            )
            # --- FIX ENDS HERE ---

            return thread
        else:
            print(f"    警告: 无法找到线程 {thread_id} 的入口函数")
            return thread  # 即使找不到入口函数也返回，后续可能修复

    def _make_thread_entry_event(self, thread: Thread) -> Optional[Event]:
        """
        为线程入口创建一个“合成事件”，让 DSL 能把 handler/entry 当成 Event 来绑定。
        这对 `edge async(dispatch -> handler)`、以及基于 handler 上下文的契约非常关键。
        """
        if not thread.entry_function:
            return None
        node = thread.entry_function
        sig = (node.get_signature() or "").strip()
        func_name = sig.split("(")[0].strip() if "(" in sig else (sig or "unknown_entry")
        props = node.properties or {}
        file = (props.get("belongFile") or props.get("file") or "unknown")
        line = (props.get("lineno") or props.get("line") or 0) or 0
        loc = Location(file=file, line=line, function=func_name)

        e = Event(
            id=f"event_entry_{thread.id}",
            type=EventType.FUNCTION_CALL,
            node=node,
            location=loc,
            target=func_name,
            is_read=False,
            is_write=False,
        )
        e.func_name = func_name
        e.args = []
        e.kind = "handler"
        e.contexts = {thread.context} if thread.context else {"Any"}
        e.metadata.update({"category": "HANDLER_ENTRY", "synthetic": True})
        return e
    
    def _assign_events_to_threads_improved(self):
        """将事件分配到线程（改进版 - 基于CFG遍历）"""
        print("  将事件分配到线程（基于CFG遍历）...")
        
        # 对每个线程，找到它执行的所有节点
        thread_nodes: Dict[Thread, Set[Node]] = {}
        
        for thread in self.threads:
            if thread.entry_function:
                # 使用CFG遍历找到线程执行的所有节点
                reachable_nodes = self._get_reachable_nodes_by_cfg(thread.entry_function)
                thread_nodes[thread] = reachable_nodes
                print(f"    {thread.id}: CFG可达节点 {len(reachable_nodes)} 个")

                # 注入线程入口合成事件（只注入一次）
                if self.ccpg is not None:
                    existing = any(getattr(e, "metadata", {}).get("synthetic") and e.id == f"event_entry_{thread.id}" for e in thread.events)
                    if not existing:
                        entry_event = self._make_thread_entry_event(thread)
                        if entry_event:
                            # 先加入CCPG再加入线程，保证可被后续阶段访问
                            self.ccpg.add_event(entry_event)
                            thread.add_event(entry_event)
        
        # 将事件分配到线程（支持多线程实例化事件副本）
        assigned_original: Set[Event] = set()
        
        # 预先构建 node -> 覆盖线程 列表
        node_to_threads: Dict[Node, List[Thread]] = defaultdict(list)
        for thread, nodes in thread_nodes.items():
            for n in nodes:
                node_to_threads[n].append(thread)
        
        for event in self.events:
            candidate_threads = node_to_threads.get(event.node, [])
            if not candidate_threads:
                # 默认分配给主线程
                if self.threads:
                    self.threads[0].add_event(event)
                    assigned_original.add(event)
                continue
            
            # 将原始事件分配给第一个线程
            first = candidate_threads[0]
            first.add_event(event)
            assigned_original.add(event)
            
            # 对余下线程克隆事件副本并加入CCPG
            for extra_thread in candidate_threads[1:]:
                if self.ccpg is None:
                    # 无法加入CCPG，只能跳过
                    continue
                new_id = f"{event.id}@{extra_thread.id}"
                try:
                    clone = replace(
                        event,
                        id=new_id,
                        thread=None,
                        order=0,
                        lockset=set(),
                        hb_successors=set(),
                        hb_predecessors=set(),
                    )
                except TypeError:
                    # 非dataclass或特化类型不兼容时，手动构造最小副本
                    clone = Event(
                        id=new_id,
                        type=event.type,
                        node=event.node,
                        location=event.location,
                        target=event.target,
                        is_read=event.is_read,
                        is_write=event.is_write,
                    )
                self.ccpg.add_event(clone)
                extra_thread.add_event(clone)
        
        # 打印统计
        for thread in self.threads:
            print(f"    {thread.id}: {len(thread.events)} 个事件")
    
    def _get_reachable_nodes_by_cfg(self, entry_node: Node) -> Set[Node]:
        """通过CFG遍历获取可达节点
        
        从entry_node开始，沿着CFG边遍历所有可达的节点
        """
        reachable = set()
        visited = set()
        queue = deque([entry_node])
        
        while queue:
            node = queue.popleft()
            if node in visited:
                continue
            
            visited.add(node)
            reachable.add(node)
            
            # 遍历所有out edges，遍历CFG和CG边
            # CG边用于覆盖函数调用，但需要在锁集分析时正确处理函数边界
            for edge in node._out_edges:
                if hasattr(edge, 'edge_type'):
                    edge_type = edge.edge_type.lower() if isinstance(edge.edge_type, str) else str(edge.edge_type)
                    if edge_type in ("cfg", "cg"):  # 遍历CFG和CG
                        to_node = edge.to_node
                        if to_node and to_node not in visited:
                            queue.append(to_node)
        
        return reachable
    
    def _identify_join_events(self):
        """识别join事件并关联到对应的线程"""
        join_events = [e for e in self.events if e.type == EventType.THREAD_JOIN]
        
        # 简化版本：按顺序关联
        child_threads = [t for t in self.threads if not t.is_main_thread()]
        
        for i, join_event in enumerate(join_events):
            if i < len(child_threads):
                child_threads[i].join_event = join_event
    
    def _build_thread_tree(self):
        """构建线程创建树
        
        验证父子关系是否正确
        """
        print("\n线程创建树:")
        self._print_thread_tree(self.threads[0] if self.threads else None, indent=0)
    
    def _print_thread_tree(self, thread: Optional[Thread], indent: int = 0):
        """递归打印线程创建树"""
        if not thread:
            return
        
        prefix = "  " * indent
        fork_info = f" [fork at {thread.fork_event.location}]" if thread.fork_event else ""
        print(f"{prefix}- {thread.id}{fork_info}")
        
        for child in thread.children:
            self._print_thread_tree(child, indent + 1)
    
    def compute_thread_concurrency_matrix(self) -> Dict[Tuple[str, str], bool]:
        """计算线程间的并发关系矩阵
        
        对于每对线程(t1, t2)，判断是否可能并发执行
        
        Returns:
            {(thread_id1, thread_id2): may_concurrent}
        """
        print("\n计算线程并发关系矩阵...")
        
        matrix = {}
        
        for i, t1 in enumerate(self.threads):
            for t2 in self.threads[i+1:]:
                may_concurrent = self._may_threads_run_concurrently(t1, t2)
                key = (t1.id, t2.id)
                matrix[key] = may_concurrent
                
                status = "可能并发" if may_concurrent else "不并发"
                print(f"  {t1.id:10s} <-> {t2.id:10s}: {status}")
        
        return matrix
    
    def _may_threads_run_concurrently(self, t1: Thread, t2: Thread) -> bool:
        """判断两个线程是否可能并发运行
        
        并发条件判定：
        1. 同一个线程 -> 不并发
        2. 祖先-后代关系 + 有join -> 不并发
        3. 祖先-后代关系 + 无join -> 可能并发（detach）
        4. 兄弟线程 -> 并发
        5. 其他关系 -> 可能并发
        """
        if t1 == t2:
            return False
        
        # 检查祖先-后代关系
        if t1.is_ancestor_of(t2):
            # t1是t2的祖先
            # 如果t2有join，则t1必须等待 -> 不并发
            if t2.join_event:
                return False
            # 如果t2没有join（detach），可能并发
            return True
        
        if t2.is_ancestor_of(t1):
            # t2是t1的祖先
            if t1.join_event:
                return False
            return True
        
        # 兄弟线程 -> 并发
        if t1.is_sibling_of(t2):
            return True
        
        # 其他情况 -> 可能并发
        return True
    
    def analyze_thread_relationships(self):
        """分析线程关系（用于调试和验证）"""
        print("\n线程关系分析:")
        
        for thread in self.threads:
            print(f"\n  {thread.id}:")
            print(f"    类型: {'主线程' if thread.is_main_thread() else '子线程'}")
            print(f"    父线程: {thread.parent.id if thread.parent else 'None'}")
            print(f"    子线程: {[c.id for c in thread.children]}")
            print(f"    入口函数: {thread.entry_function.get_signature()[:40] if thread.entry_function else 'None'}")
            print(f"    fork事件: {thread.fork_event.location if thread.fork_event else 'None'}")
            print(f"    join事件: {thread.join_event.location if thread.join_event else 'None'}")
            print(f"    事件数: {len(thread.events)}")


# 替换旧的ThreadAnalyzer
ThreadAnalyzer = ImprovedThreadAnalyzer

