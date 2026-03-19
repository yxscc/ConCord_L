"""
污点分析器

负责在CPG上执行“着色”算法，以追踪对象实例。
"""
from typing import Dict, Tuple, Set
from concord.cpg import CPG, Node
from concord.cpg.taint import TaintTracker, Color

import re

# 假设的内存分配函数列表
MALLOC_FUNCS = {"kzalloc", "kmalloc", "malloc"}
# 初始化函数列表 (将第一个参数视为污点源)
INIT_FUNCS = {"INIT_WORK", "mock_INIT_WORK"}

class TaintAnalyzer:
    def __init__(self, cpg: CPG):
        self.cpg = cpg
        self.tracker = TaintTracker()

    def run_analysis(self) -> Dict[Tuple[str, str], Set[Color]]:
        """
        执行污点分析并返回最终的 taint map。
        """
        print("  开始执行污点分析...")
        
        # 1. 寻找污点源 (内存分配点、初始化点、全局变量)
        sources = self._find_taint_sources()
        print(f"    - 找到了 {len(sources)} 个污点源 (内存分配/初始化/全局变量)。")
        
        # 2. 传播污点
        self._propagate_taint(sources)
        
        print("  污点分析完成 (原型)。")
        return self.tracker.taint_map

    def _find_taint_sources(self) -> list:
        """
        遍历CPG，查找所有内存分配调用、初始化调用以及全局变量，并创建初始颜色。
        """
        sources = []
        # 1. CPG 中没有 "Call" 类型，需遍历所有节点并检查 signature
        all_nodes = self.cpg.get_all_nodes()
        
        for node in all_nodes:
            signature = node.get_signature()
            stmt_type = node.stmt_type if hasattr(node, 'stmt_type') else ""
            
            # --- Case C: 全局变量声明 ---
            # 逻辑: 声明语句且不属于任何函数 (function_id 为 None)
            # 这对于并发分析至关重要，因为全局变量是天然的共享资源
            if stmt_type == "DeclarationStatement" and node.function_id is None:
                # 尝试从签名中提取变量名
                # 简单正则: 匹配最后一个单词 (忽略指针星号)
                # 例如: "struct mock_rdma_cm_id g_cm_id;" -> "g_cm_id"
                match = re.search(r'(?:\*|\s)(\w+)\s*(?:=|;)', signature)
                if match:
                    var_name = match.group(1)
                    # 只有当它看起来像我们要分析的对象时才追踪? 
                    # 暂时追踪所有全局变量，保持轻量级，过滤留给查询阶段
                    new_color = self.tracker.new_color()
                    self.tracker.add_taint(node.id, var_name, new_color)
                    sources.append(node)
                    
                    # 全局变量通常作为 DFG 的起点
                    for dfg_edge in node.get_dfg_edges():
                        target_node = dfg_edge.to_node
                        if target_node:
                            self.tracker.add_taint(target_node.id, target_node.get_signature(), new_color)
                            if target_node not in sources:
                                sources.append(target_node)
                    continue

            # 简单判断是否为函数调用: 包含 '('
            if '(' not in signature:
                continue
                
            # --- Case A: 内存分配 (malloc/kzalloc) ---
            found_malloc = False
            for malloc_func in MALLOC_FUNCS:
                if malloc_func in signature:
                    found_malloc = True
                    # 这是一个污点源，创建一个新颜色
                    new_color = self.tracker.new_color()
                    # ... (后续处理相同)
                    self.tracker.add_taint(node.id, malloc_func, new_color)
                    sources.append(node)
                    
                    for dfg_edge in node.get_dfg_edges():
                        target_node = dfg_edge.to_node
                        if target_node:
                            self.tracker.add_taint(target_node.id, target_node.get_signature(), new_color)
                            if target_node not in sources:
                                sources.append(target_node)
                    break
            
            if found_malloc:
                continue

            # --- Case B: 对象初始化 (INIT_WORK) ---
            for init_func in INIT_FUNCS:
                if init_func in signature:
                    new_color = self.tracker.new_color()
                    
                    self.tracker.add_taint(node.id, init_func, new_color)
                    
                    # 检查入边
                    for in_edge in node.get_in_edges():
                        source_node = in_edge.from_node
                        if source_node:
                            self.tracker.add_taint(source_node.id, source_node.get_signature(), new_color)
                            if source_node not in sources:
                                sources.append(source_node)
                    break
                            
        return sources

    def _propagate_taint(self, sources: list):
        """
        (v3.1 Engine) 从污点源开始，在CPG的DFG子图上传播颜色。
        使用一个轻量级的 worklist 不动点算法。
        """
        print(f"    - 开始从 {len(sources)} 个源传播污点...")
        # 使用 set 来优化 worklist 的查找效率，避免重复处理
        # sources 可能包含重复节点，去重
        unique_sources = list(set(sources))
        worklist = unique_sources
        in_worklist = set(node.id for node in unique_sources)
        
        processed_count = 0
        
        while worklist:
            current_node = worklist.pop(0)
            in_worklist.remove(current_node.id)
            processed_count += 1
            
            # 获取当前节点的颜色集合
            current_colors = self.tracker.get_taint(current_node.id, current_node.get_signature())
            if not current_colors:
                continue

            # 遍历所有DFG出边
            for dfg_edge in current_node.get_dfg_edges():
                # 修复: 使用 .to_node 而不是 .get_target()
                next_node = dfg_edge.to_node
                
                if not next_node:
                    continue
                
                # 获取 next_node 当前的颜色
                next_colors_before = self.tracker.get_taint(next_node.id, next_node.get_signature()).copy()
                
                # 核心传播逻辑：集合并集 (Union)
                # 将当前节点的所有颜色传播给下游节点
                changed = False
                for color in current_colors:
                    if color not in next_colors_before:
                        self.tracker.add_taint(next_node.id, next_node.get_signature(), color)
                        changed = True
                
                # 如果颜色集合发生变化（不动点未达到），且不在 worklist 中，则加入
                if changed:
                    if next_node.id not in in_worklist:
                        worklist.append(next_node)
                        in_worklist.add(next_node.id)
        
        print(f"    - 污点传播完成。共处理了 {processed_count} 次节点更新。Tracker中共有 {len(self.tracker.taint_map)} 条记录。")
