"""
CPG 边定义 (基于 C2Graph 的轻量级设计)

C2Graph 的边有三种类型：
- CFG (Control Flow Graph): 控制流边
- DFG (Data Flow Graph): 数据流边
- CG (Call Graph): 调用图边
"""

from typing import Optional, TYPE_CHECKING, Union
from dataclasses import dataclass
from enum import Enum

if TYPE_CHECKING:
    from .node import Node


class EdgeType(Enum):
    """边类型枚举"""
    CFG = "CFG"  # 控制流边
    DFG = "DFG"  # 数据流边
    CG = "CG"    # 调用图边
    
    # ACFG 新增边
    SPAWN = "SPAWN"  # 异步任务孵化边
    SYNC_BARRIER = "SYNC_BARRIER"  # 同步屏障边


@dataclass
class CfgEdge:
    """
    CFG 边（控制流）
    
    属性：
    - value: "TRUE", "FALSE", 或 "EMPTY"
    """
    to_node_id: str
    value: str  # "TRUE", "FALSE", "EMPTY"
    to_node: Optional['Node'] = None


@dataclass
class DfgEdge:
    """
    DFG 边（数据流）
    
    属性：
    - symbol: 数据符号（变量名）
    - define_operation_like: 定义操作类型（默认为 "none"）
    """
    to_node_id: str
    symbol: str
    define_operation_like: str = "none"
    to_node: Optional['Node'] = None


@dataclass
class CgEdge:
    """
    CG 边（调用图）
    
    属性：
    - data: 调用数据（函数名或参数）
    """
    to_node_id: str
    data: str
    to_node: Optional['Node'] = None


# 兼容性：通用 Edge 类
@dataclass
class Edge:
    """
    通用 CPG 边（兼容不同格式）
    """
    id: str
    from_node_id: str
    to_node_id: str
    edge_type: Union[str, EdgeType]  # CFG, DFG, CG 等
    
    # 运行时引用（可选）
    from_node: Optional['Node'] = None
    to_node: Optional['Node'] = None
    
    properties: dict = None
    
    def __hash__(self):
        return hash(self.id)
    
    def __eq__(self, other):
        if isinstance(other, Edge):
            return self.id == other.id
        return False
    
    def connect_nodes(self, from_node: 'Node', to_node: 'Node'):
        """连接两个节点"""
        self.from_node = from_node
        self.to_node = to_node
        
        # 双向连接
        from_node.add_out_edge(self)
        to_node.add_in_edge(self)
        
        # 根据边类型添加到对应的集合
        edge_type_str = self.edge_type if isinstance(self.edge_type, str) else self.edge_type.name
        # 兼容：Gremlin/C2Graph 常用 "cfg/dfg/cg" 小写标签
        edge_type_str = str(edge_type_str).upper()
        
        if edge_type_str == "CFG":
            from_node.add_cfg_edge(self)
            to_node.add_cfg_edge(self)
        elif edge_type_str == "DFG":
            from_node.add_dfg_edge(self)
            to_node.add_dfg_edge(self)
        elif edge_type_str == "CG":
            from_node.add_cg_edge(self)
            to_node.add_cg_edge(self)
        elif edge_type_str == EdgeType.SPAWN.name:
            from_node.add_spawn_edge(self)
            to_node.add_spawn_edge(self)
        elif edge_type_str == EdgeType.SYNC_BARRIER.name:
            from_node.add_sync_barrier_edge(self)
            to_node.add_sync_barrier_edge(self)