"""
线程分析器

识别程序中的所有线程，构建线程创建树，并将事件分配到线程
"""

from typing import List, Set, Dict, Optional
from collections import defaultdict, deque

from concord.cpg import CPG, Node
from .event import Event, EventType
from .thread import Thread


class ThreadAnalyzer:
    """线程分析器
    
    主要功能：
    1. 识别所有线程（主线程 + 子线程）
    2. 构建线程创建树（父子关系）
    3. 找到每个线程的入口函数
    4. 将事件分配到对应的线程
    """
    
    def __init__(self, cpg: CPG, events: List[Event]):
        self.cpg = cpg
        self.events = events
        self.threads: List[Thread] = []
        self.threads_by_id: Dict[str, Thread] = {}
    
    def analyze(self) -> List[Thread]:
        """分析线程"""
        print("开始线程分析...")
        
        # 1. 创建主线程
        main_thread = self._create_main_thread()
        self.threads.append(main_thread)
        self.threads_by_id[main_thread.id] = main_thread
        print(f"  创建主线程: {main_thread.id}")
        
        # 2. 从thread_create事件识别子线程
        create_events = [e for e in self.events if e.type == EventType.THREAD_CREATE]
        print(f"  发现 {len(create_events)} 个线程创建点")
        
        for i, create_event in enumerate(create_events):
            thread_id = f"thread_{i+1}"
            child_thread = self._create_thread_from_fork(create_event, main_thread, thread_id)
            self.threads.append(child_thread)
            self.threads_by_id[child_thread.id] = child_thread
            print(f"  创建线程: {child_thread.id}")
        
        # 3. 将事件分配到线程
        self._assign_events_to_threads()
        
        print(f"线程分析完成，共 {len(self.threads)} 个线程")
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
        
        return main_thread
    
    def _find_main_function(self) -> Optional[Node]:
        """查找main函数"""
        # 查找名为"main"的函数
        func_nodes = self.cpg.get_nodes_by_type("FunctionDefStatement")
        
        for node in func_nodes:
            signature = node.get_signature()
            name = node.properties.get('name', '') or node.properties.get('NAME', '')
            
            if 'main' in name.lower() or 'main' in signature.lower():
                return node
        
        return None
    
    def _create_thread_from_fork(self, fork_event: Event, parent: Thread, thread_id: str) -> Thread:
        """从fork事件创建线程"""
        thread = Thread(thread_id)
        thread.parent = parent
        thread.fork_event = fork_event
        parent.children.add(thread)
        
        # 查找线程入口函数
        entry_func = self._find_thread_entry(fork_event)
        if entry_func:
            thread.entry_function = entry_func
            thread.functions.add(entry_func)
        
        return thread
    
    def _find_thread_entry(self, fork_event: Event) -> Optional[Node]:
        """查找线程入口函数
        
        从pthread_create的参数中提取：
        pthread_create(&tid, NULL, thread_func, arg)
                                     ^^^^^^^^^^^
        """
        signature = fork_event.node.get_signature()
        
        # 尝试提取第三个参数（线程函数）
        import re
        
        # pthread_create pattern
        match = re.search(r'pthread_create\s*\([^,]+,\s*[^,]+,\s*([^,\)]+)', signature)
        if match:
            func_name = match.group(1).strip()
            # 在CPG中查找这个函数
            return self._find_function_by_name(func_name)
        
        # std::thread pattern
        match = re.search(r'std::thread\s*\(([^,\)]+)', signature)
        if match:
            func_name = match.group(1).strip()
            return self._find_function_by_name(func_name)
        
        return None
    
    def _find_function_by_name(self, func_name: str) -> Optional[Node]:
        """根据名称查找函数"""
        func_nodes = self.cpg.get_nodes_by_type("FunctionDefStatement")
        
        for node in func_nodes:
            name = node.properties.get('name', '') or node.properties.get('NAME', '')
            signature = node.get_signature()
            
            if func_name in name or func_name in signature:
                return node
        
        return None
    
    def _assign_events_to_threads(self):
        """将事件分配到线程
        
        策略：
        1. 主线程：分配主函数内的所有事件
        2. 子线程：分配线程入口函数及其调用的函数内的事件
        
        简化版本：
        - 如果事件是thread_create，分配给创建线程（通常是main）
        - 如果事件的位置在某个线程的入口函数内，分配给该线程
        - 默认分配给主线程
        """
        print("  将事件分配到线程...")
        
        # 构建函数到线程的映射
        func_to_thread: Dict[Node, Thread] = {}
        for thread in self.threads:
            if thread.entry_function:
                func_to_thread[thread.entry_function] = thread
                
                # 获取该函数调用的所有函数（简化：只考虑直接调用）
                # TODO: 更精确的函数调用图分析
        
        # 分配事件
        for event in self.events:
            assigned = False
            
            # 特殊处理：thread_create事件分配给创建者（通常是main）
            if event.type == EventType.THREAD_CREATE:
                # 分配给主线程或父线程
                self.threads[0].add_event(event)  # 简化：分配给第一个线程（main）
                assigned = True
                continue
            
            # 根据位置分配
            # 简化版本：使用位置信息中的函数名匹配
            event_func_name = event.location.function
            
            for func, thread in func_to_thread.items():
                func_name = func.properties.get('name', '')
                if event_func_name and func_name and event_func_name in func_name:
                    thread.add_event(event)
                    assigned = True
                    break
            
            # 如果无法分配，默认分配给主线程
            if not assigned:
                self.threads[0].add_event(event)
        
        # 打印统计
        for thread in self.threads:
            print(f"    {thread.id}: {len(thread.events)} 个事件")
    
    def _get_reachable_nodes(self, entry_node: Node) -> Set[Node]:
        """获取从entry_node可达的所有CPG节点（BFS）"""
        reachable = set()
        visited = set()
        queue = deque([entry_node])
        
        while queue:
            node = queue.popleft()
            if node in visited:
                continue
            visited.add(node)
            reachable.add(node)
            
            # 遍历CFG后继
            for edge in node.out_edges:
                if hasattr(edge, 'edge_type') and edge.edge_type == "CFG":
                    to_node = edge.to_node
                    if to_node and to_node not in visited:
                        queue.append(to_node)
        
        return reachable

