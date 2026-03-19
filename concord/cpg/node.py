"""
CPG 节点定义 (基于 C2Graph 的轻量级设计)

C2Graph 的 CPG 是语句级别的简化 CPG，专注于：
- 语句（Statement）级别的抽象
- 三种类型的边：CFG（控制流）、DFG（数据流）、CG（调用图）
"""

from typing import Dict, Set, Optional, Any, TYPE_CHECKING
from dataclasses import dataclass, field

if TYPE_CHECKING:
    from .edge import Edge


@dataclass
class Node:
    """
    CPG 节点（语句级别）
    
    C2Graph 的节点主要是语句（Statement），包括：
    - FunctionDefStatement: 函数定义
    - DeclarationStatement: 变量声明
    - ExpressionStatement: 表达式语句
    - IfStatement, WhileStatement: 控制流语句
    等
    """
    id: str
    stmt_type: str  # 语句类型，如 FunctionDefStatement, DeclarationStatement 等
    function_id: Optional[int] = None  # 所属函数 ID
    properties: Dict[str, Any] = field(default_factory=dict)
    signature: str = ""  # 语句签名
    
    # 边的集合（运行时填充）
    _in_edges: Set['Edge'] = field(default_factory=set, repr=False)
    _out_edges: Set['Edge'] = field(default_factory=set, repr=False)
    _cfg_edges: Set['Edge'] = field(default_factory=set, repr=False)
    _dfg_edges: Set['Edge'] = field(default_factory=set, repr=False)
    _cg_edges: Set['Edge'] = field(default_factory=set, repr=False)
    
    # ACFG 新增边集合
    _spawn_edges: Set['Edge'] = field(default_factory=set, repr=False)
    _sync_barrier_edges: Set['Edge'] = field(default_factory=set, repr=False)
    
    def __hash__(self):
        return hash(self.id)
    
    def __eq__(self, other):
        if isinstance(other, Node):
            return self.id == other.id
        return False
    
    def get_signature(self) -> str:
        """获取语句签名（代码内容）"""
        return self.signature
    
    def get_stmt_type(self) -> str:
        """获取语句类型"""
        return self.stmt_type
    
    def get_line_number(self) -> Optional[int]:
        """获取行号"""
        return self.properties.get("lineno")
    
    def get_file_name(self) -> str:
        """获取文件名"""
        return self.properties.get("belongFile") or self.properties.get("file") or ""
    
    def add_in_edge(self, edge: 'Edge'):
        """添加入边"""
        self._in_edges.add(edge)
    
    def add_out_edge(self, edge: 'Edge'):
        """添加出边"""
        self._out_edges.add(edge)
    
    def add_cfg_edge(self, edge: 'Edge'):
        """添加 CFG 边"""
        self._cfg_edges.add(edge)
    
    def add_dfg_edge(self, edge: 'Edge'):
        """添加 DFG 边"""
        self._dfg_edges.add(edge)
    
    def add_cg_edge(self, edge: 'Edge'):
        """添加 CG 边"""
        self._cg_edges.add(edge)
        
    def add_spawn_edge(self, edge: 'Edge'):
        """添加 SPAWN 边（ACFG）"""
        self._spawn_edges.add(edge)
        
    def add_sync_barrier_edge(self, edge: 'Edge'):
        """添加 SYNC_BARRIER 边（ACFG）"""
        self._sync_barrier_edges.add(edge)

    
    def get_in_edges(self) -> Set['Edge']:
        """获取所有入边"""
        return self._in_edges
    
    def get_out_edges(self) -> Set['Edge']:
        """获取所有出边"""
        return self._out_edges
    
    def get_cfg_edges(self) -> Set['Edge']:
        """获取 CFG 边"""
        return self._cfg_edges
    
    def get_dfg_edges(self) -> Set['Edge']:
        """获取 DFG 边"""
        return self._dfg_edges
    
    def get_cg_edges(self) -> Set['Edge']:
        """获取 CG 边"""
        return self._cg_edges
    
    def get_spawn_edges(self) -> Set['Edge']:
        """获取 SPAWN 边（ACFG）"""
        return self._spawn_edges
    
    def get_sync_barrier_edges(self) -> Set['Edge']:
        """获取 SYNC_BARRIER 边（ACFG）"""
        return self._sync_barrier_edges
