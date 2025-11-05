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

from concord.cpg import CPG, Node
from .event import Event, EventType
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
        """分析线程（改进版）"""
        print("开始线程分析（改进版）...")
        
        # 0. 建立Node到Event的映射
        for event in self.events:
            self.node_to_events[event.node].append(event)
        
        # 1. 创建主线程
        main_thread = self._create_main_thread()
        self.threads.append(main_thread)
        self.threads_by_id[main_thread.id] = main_thread
        print(f"  ✓ 创建主线程: {main_thread.id}")
        
        # 2. 从thread_create事件识别子线程
        create_events = [e for e in self.events if e.type == EventType.THREAD_CREATE]
        print(f"  发现 {len(create_events)} 个线程创建点")
        
        for i, create_event in enumerate(create_events):
            thread_id = f"thread_{i+1}"
            child_thread = self._create_thread_from_fork_improved(create_event, main_thread, thread_id)
            
            if child_thread:
                self.threads.append(child_thread)
                self.threads_by_id[child_thread.id] = child_thread
                print(f"  ✓ 创建线程: {child_thread.id}")
                
                # 显示线程入口
                if child_thread.entry_function:
                    print(f"    入口函数: {child_thread.entry_function.get_signature()[:50]}")
        
        # 3. 将事件分配到线程（改进版：基于CFG）
        self._assign_events_to_threads_improved()
        
        # 4. 识别join事件
        self._identify_join_events()
        
        # 5. 构建线程创建树关系
        self._build_thread_tree()
        
        print(f"线程分析完成，共 {len(self.threads)} 个线程")
        
        # 打印详细信息
        for thread in self.threads:
            parent_info = f" (parent: {thread.parent.id})" if thread.parent else ""
            children_info = f", {len(thread.children)} children" if thread.children else ""
            print(f"  - {thread.id}: {len(thread.events)} 个事件{parent_info}{children_info}")
        
        return self.threads
    
    def _create_main_thread(self) -> Thread:
        """创建主线程"""
        main_thread = Thread("main")
        main_thread.set_main_thread(True)
        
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
        thread.parent = parent
        thread.fork_event = fork_event
        parent.children.add(thread)
        
        # 查找线程入口函数（改进版）
        entry_func = self._find_thread_entry_improved(fork_event)
        if entry_func:
            thread.entry_function = entry_func
            thread.functions.add(entry_func)
            self.thread_entry_nodes[thread] = entry_func
            return thread
        else:
            print(f"    警告: 无法找到线程 {thread_id} 的入口函数")
            return thread  # 即使找不到入口函数也返回，后续可能修复
    
    def _find_thread_entry_improved(self, fork_event: Event) -> Optional[Node]:
        """查找线程入口函数（改进版）
        
        策略：
        1. 从fork事件的target提取函数名
        2. 在CPG中查找匹配的函数定义节点
        3. 使用多种匹配策略
        """
        thread_func_name = fork_event.target
        if not thread_func_name:
            return None
        
        print(f"    查找线程函数: {thread_func_name}")
        
        # 策略1: 精确匹配函数定义
        for node in self.cpg.get_all_nodes():
            signature = node.get_signature()
            
            # 检查JSON属性
            json_str = node.properties.get('json', '')
            if json_str:
                try:
                    json_data = json.loads(json_str)
                    if json_data.get('_type') == 'FunctionDef':
                        func_id = json_data.get('func', {}).get('id', '')
                        if func_id == thread_func_name:
                            print(f"      ✓ 找到函数定义 (精确匹配): {signature[:50]}")
                            return node
                except:
                    pass
            
            # 检查签名匹配
            if signature.startswith(thread_func_name + '('):
                print(f"      ✓ 找到函数定义 (签名匹配): {signature[:50]}")
                return node
        
        # 策略2: 模糊匹配
        for node in self.cpg.get_all_nodes():
            signature = node.get_signature()
            if thread_func_name in signature and '(' in signature:
                print(f"      ~ 找到可能的函数 (模糊匹配): {signature[:50]}")
                return node
        
        print(f"      ✗ 未找到函数定义")
        return None
    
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

