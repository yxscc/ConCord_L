"""
CPG 图定义 (基于 C2Graph 的轻量级设计)

C2Graph 的 CPG 是语句级别的简化 CPG，包含：
- 节点：语句>= level=abstract
- 边：CFG、DFG、CG 三种类型
"""

from typing import Dict, Set, Optional, List
from collections import defaultdict
from .node import Node
from .edge import Edge, EdgeType


class CPG:
    """
    Code Property Graph
    
    轻量级的 CPG 表示，专注于语句级别的抽象
    """
    
    def __init__(self):
        self.nodes: Dict[str, Node] = {}  # id -> Node
        self.edges: List[Edge] = []
        
        # 索引结构（参考 ConCodeQL 的设计）
        self.type_to_nodes: Dict[str, Set[Node]] = defaultdict(set)
        self.file_to_nodes: Dict[str, Set[Node]] = defaultdict(set)
        self.function_nodes: Set[Node] = set()
        
    def add_node(self, node: Node):
        """添加节点"""
        self.nodes[node.id] = node
        self.type_to_nodes[node.stmt_type].add(node)
        
        # 索引文件
        filename = node.get_file_name()
        if filename:
            self.file_to_nodes[filename].add(node)
        
        # 索引函数节点
        if node.stmt_type == "FunctionDefStatement":
            self.function_nodes.add(node)
    
    def add_edge(self, edge: Edge):
        """添加边"""
        self.edges.append(edge)
        
        # 连接节点
        from_node = self.nodes.get(edge.from_node_id)
        to_node = self.nodes.get(edge.to_node_id)
        
        if from_node and to_node:
            edge.connect_nodes(from_node, to_node)

    def add_edge_by_nodes(self, from_node: Node, to_node: Node, edge_type: EdgeType, properties: dict = None):
        """通过节点对象直接添加边"""
        edge_id = f"{from_node.id}-{to_node.id}-{edge_type.name}"
        edge = Edge(
            id=edge_id,
            from_node_id=from_node.id,
            to_node_id=to_node.id,
            edge_type=edge_type, # 直接存储枚举成员
            properties=properties or {}
        )
        self.add_edge(edge)

    def find_node(self, node_id: str) -> Optional[Node]:
        """根据 ID 查找节点"""
        return self.nodes.get(node_id)
    
    def get_nodes_by_type(self, stmt_type: str) -> Set[Node]:
        """根据语句类型获取节点"""
        return self.type_to_nodes.get(stmt_type, set())
    
    def get_nodes_by_file(self, filename: str) -> Set[Node]:
        """根据文件名获取节点"""
        return self.file_to_nodes.get(filename, set())
    
    def get_function_nodes(self) -> Set[Node]:
        """获取所有函数节点"""
        return self.function_nodes
    
    def is_main_node(self, node: Node) -> bool:
        """判断是否为 main 函数"""
        if node.stmt_type == "FunctionDefStatement":
            signature = node.get_signature()
            return "main" in signature.lower()
        return False
    
    def get_all_nodes(self) -> Set[Node]:
        """获取所有节点"""
        return set(self.nodes.values())
    
    def get_all_edges(self) -> List[Edge]:
        """获取所有边"""
        return self.edges
    
    def size(self) -> tuple:
        """返回图的大小 (节点数, 边数)"""
        return len(self.nodes), len(self.edges)
