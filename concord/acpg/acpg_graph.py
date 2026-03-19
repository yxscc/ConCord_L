"""
Node-level A-CPG graph view.

统一遍历：
- CFG / DFG / CG（来自基础 CPG）
- SPAWN / SYNC_BARRIER（Augmentation 注入）

说明：这是“只读视图”，真正的边仍存储在 CPG 的 Node/Edge 上。
"""

from __future__ import annotations

from collections import deque
from dataclasses import dataclass
from typing import Dict, Iterable, Iterator, List, Optional, Set, Tuple, Union

from concord.cpg.cpg import CPG
from concord.cpg.node import Node
from concord.cpg.edge import Edge, EdgeType


def _edge_type_name(et: Union[str, EdgeType]) -> str:
    if isinstance(et, EdgeType):
        return et.value
    return str(et)


def _as_edge_type_set(types: Iterable[Union[str, EdgeType]]) -> Set[str]:
    return {_edge_type_name(t).upper() for t in types}


@dataclass
class ACPG:
    cpg: CPG

    def successors(
        self,
        node: Node,
        edge_types: Iterable[Union[str, EdgeType]] = (EdgeType.CFG, EdgeType.SPAWN),
    ) -> Iterator[Node]:
        allow = _as_edge_type_set(edge_types)
        for e in node.get_out_edges():
            if _edge_type_name(e.edge_type).upper() not in allow:
                continue
            if e.to_node is not None:
                yield e.to_node

    def predecessors(
        self,
        node: Node,
        edge_types: Iterable[Union[str, EdgeType]] = (EdgeType.CFG, EdgeType.SPAWN),
    ) -> Iterator[Node]:
        allow = _as_edge_type_set(edge_types)
        for e in node.get_in_edges():
            if _edge_type_name(e.edge_type).upper() not in allow:
                continue
            if e.from_node is not None:
                yield e.from_node

    def bfs_path(
        self,
        sources: Iterable[Node],
        targets: Set[str],
        edge_types: Iterable[Union[str, EdgeType]] = (EdgeType.CFG, EdgeType.SPAWN),
        stop_nodes: Optional[Set[str]] = None,
        limit: int = 200000,
    ) -> Optional[List[str]]:
        """
        从 sources 前向 BFS，若命中 targets（以 node_id 集合表示）返回一条 node_id 路径。
        stop_nodes：遇到这些节点则不继续扩展（但它本身若是 target 仍算命中）。
        """
        stop_nodes = stop_nodes or set()
        q = deque()
        parent: Dict[str, Optional[str]] = {}

        for s in sources:
            parent[s.id] = None
            q.append(s)

        steps = 0
        while q:
            cur = q.popleft()
            steps += 1
            if steps > limit:
                return None

            if cur.id in targets:
                # reconstruct
                path: List[str] = []
                x: Optional[str] = cur.id
                while x is not None:
                    path.append(x)
                    x = parent.get(x)
                path.reverse()
                return path

            if cur.id in stop_nodes:
                continue

            for nxt in self.successors(cur, edge_types=edge_types):
                if nxt.id in parent:
                    continue
                parent[nxt.id] = cur.id
                q.append(nxt)

        return None

