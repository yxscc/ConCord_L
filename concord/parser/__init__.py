"""
CPG 解析器模块

支持从不同源读取 CPG：
1. Gremlin Server (C2Graph 生成的数据)
2. JSON 格式
3. DOT 格式（可选，兼容 Joern）
"""

from .gremlin_loader import GremlinLoader
from .gremlin_ws_loader import GremlinWebSocketLoader

__all__ = ['GremlinLoader', 'GremlinWebSocketLoader']


