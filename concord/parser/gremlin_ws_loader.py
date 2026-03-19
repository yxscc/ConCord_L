"""
Gremlin Server CPG 加载器 (WebSocket版本)

使用gremlinpython通过WebSocket连接到Gremlin Server
与C2Graph使用相同的连接方式
"""

from gremlin_python.driver import client, serializer
from typing import Optional, List, Dict, Any, Tuple
from concord.cpg import CPG, Node, Edge
import json
import os
from concurrent.futures import ThreadPoolExecutor, as_completed


class GremlinWebSocketLoader:
    """
    通过WebSocket从Gremlin Server加载CPG
    
    使用gremlinpython库，与C2Graph相同的连接方式
    """
    
    def __init__(
        self,
        host: str = "localhost",
        port: int = 7687,
        load_batch_size: Optional[int] = None,
        load_workers: Optional[int] = None,
    ):
        """
        初始化Gremlin WebSocket客户端
        
        Args:
            host: Gremlin Server 主机地址
            port: Gremlin Server WebSocket端口 (通常是7687或8182)
            load_batch_size: 分批加载大小（节点/边）。默认读取环境变量 CONCORD_GREMLIN_BATCH_SIZE，否则 5000。
            load_workers: 并发加载线程数。默认读取环境变量 CONCORD_GREMLIN_WORKERS，否则 1（保守，避免压垮远端 Gremlin）。
        """
        self.host = host
        self.port = port
        self.url = f"ws://{host}:{port}/gremlin"
        self.client = None

        # 默认值：优先从环境变量读取，避免破坏现有行为
        if load_batch_size is None:
            load_batch_size = int(os.environ.get("CONCORD_GREMLIN_BATCH_SIZE", "5000"))
        if load_workers is None:
            load_workers = int(os.environ.get("CONCORD_GREMLIN_WORKERS", "1"))

        self.load_batch_size = max(1, int(load_batch_size))
        self.load_workers = max(1, int(load_workers))
    
    def connect(self):
        """建立连接"""
        if self.client is None:
            self.client = client.Client(
                self.url, 
                'g',
                message_serializer=serializer.GraphSONSerializersV3d0()
            )
    
    def close(self):
        """关闭连接"""
        if self.client:
            self.client.close()
            self.client = None
    
    def execute_query(self, gremlin_script: str):
        """
        执行Gremlin查询
        
        Args:
            gremlin_script: Gremlin查询脚本
            
        Returns:
            查询结果
        """
        self.connect()
        try:
            result_set = self.client.submit(gremlin_script)
            results = result_set.all().result()
            return results
        except Exception as e:
            print(f"Gremlin查询失败: {e}")
            raise

    def _execute_query_new_client(self, gremlin_script: str):
        """
        用“独立 client”执行查询（给并发分页使用，避免共享同一个 client 的线程安全问题）。
        """
        c = client.Client(
            self.url,
            "g",
            message_serializer=serializer.GraphSONSerializersV3d0(),
        )
        try:
            rs = c.submit(gremlin_script)
            return rs.all().result()
        finally:
            try:
                c.close()
            except Exception:
                pass

    @staticmethod
    def _build_node_from_gremlin(node_data: Dict[str, Any]) -> Node:
        node_id = str(node_data["id"])
        node_type = node_data.get("label", "unknown")
        properties = node_data.get("properties", {}) or {}

        signature = ""
        if "code" in properties:
            code_list = properties["code"]
            if code_list:
                signature = code_list[0] if isinstance(code_list, list) else code_list

        node_properties: Dict[str, Any] = {}
        for key, value in properties.items():
            if value:
                node_properties[key] = value[0] if isinstance(value, list) and len(value) > 0 else value

        return Node(
            id=node_id,
            stmt_type=node_type,
            properties=node_properties,
            signature=signature,
        )

    @staticmethod
    def _build_edge_from_gremlin(edge_data: Dict[str, Any]) -> Edge:
        # edge properties are optional; we keep them to support DFG binding etc.
        props = edge_data.get("properties", {}) or {}
        edge_properties: Dict[str, Any] = {}
        for key, value in props.items():
            if value is None:
                continue
            # Gremlin valueMap() may return list values; keep a flattened scalar where possible
            edge_properties[key] = value[0] if isinstance(value, list) and len(value) > 0 else value
        return Edge(
            id=str(edge_data["id"]),
            from_node_id=str(edge_data["from"]),
            to_node_id=str(edge_data["to"]),
            edge_type=edge_data.get("label", "unknown"),
            properties=edge_properties,
        )
    
    def test_connection(self) -> bool:
        """测试与Gremlin Server的连接"""
        try:
            result = self.execute_query("g.V().limit(1).count()")
            return True
        except Exception as e:
            print(f"连接测试失败: {e}")
            return False
    
    def get_node_count(self) -> int:
        """获取节点数量"""
        try:
            result = self.execute_query("g.V().count()")
            if result and len(result) > 0:
                return int(result[0])
            return 0
        except Exception as e:
            print(f"获取节点数量失败: {e}")
            return 0
    
    def get_edge_count(self) -> int:
        """获取边数量"""
        try:
            result = self.execute_query("g.E().count()")
            if result and len(result) > 0:
                return int(result[0])
            return 0
        except Exception as e:
            print(f"获取边数量失败: {e}")
            return 0
    
    def load_cpg(self) -> CPG:
        """
        从Gremlin Server加载完整的CPG
        
        Returns:
            CPG对象
        """
        print("从Gremlin Server加载CPG...")
        
        # 创建CPG
        cpg = CPG()
        
        # 分批加载节点（可选并发）
        print("加载节点...")
        n_total = self.get_node_count()
        batch = self.load_batch_size
        workers = self.load_workers

        def node_query(st: int, ed: int) -> str:
            # range 是 [st, ed)，为了分页稳定性加 order().by(id())
            return (
                "g.V()"
                ".order().by(id())"
                f".range({st},{ed})"
                ".project('id','label','properties')"
                ".by(id()).by(label()).by(valueMap())"
            )

        try:
            if workers <= 1 or n_total <= batch:
                for st in range(0, n_total, batch):
                    ed = min(st + batch, n_total)
                    res = self.execute_query(node_query(st, ed))
                    for nd in res:
                        cpg.add_node(self._build_node_from_gremlin(nd))
            else:
                with ThreadPoolExecutor(max_workers=workers) as ex:
                    futs = {
                        ex.submit(self._execute_query_new_client, node_query(st, min(st + batch, n_total))): (st, min(st + batch, n_total))
                        for st in range(0, n_total, batch)
                    }
                    for fut in as_completed(futs):
                        res = fut.result()
                        for nd in res:
                            cpg.add_node(self._build_node_from_gremlin(nd))
        except Exception as e:
            # 保守降级：并发/分页失败则回退到原始全量查询
            print(f"节点分页加载失败，回退到全量加载（原因: {e}）")
            nodes_result = self.execute_query("g.V().project('id', 'label', 'properties').by(id()).by(label()).by(valueMap())")
            for nd in nodes_result:
                cpg.add_node(self._build_node_from_gremlin(nd))

        print(f"已加载 {len(cpg.nodes)} 个节点")

        # 分批加载边（可选并发）
        print("加载边...")
        e_total = self.get_edge_count()

        def edge_query(st: int, ed: int) -> str:
            return (
                "g.E()"
                ".order().by(id())"
                f".range({st},{ed})"
                ".project('id','label','from','to','properties')"
                ".by(id()).by(label()).by(outV().id()).by(inV().id()).by(valueMap())"
            )

        try:
            if workers <= 1 or e_total <= batch:
                for st in range(0, e_total, batch):
                    ed = min(st + batch, e_total)
                    res = self.execute_query(edge_query(st, ed))
                    for edata in res:
                        cpg.add_edge(self._build_edge_from_gremlin(edata))
            else:
                with ThreadPoolExecutor(max_workers=workers) as ex:
                    futs = {
                        ex.submit(self._execute_query_new_client, edge_query(st, min(st + batch, e_total))): (st, min(st + batch, e_total))
                        for st in range(0, e_total, batch)
                    }
                    for fut in as_completed(futs):
                        res = fut.result()
                        for edata in res:
                            cpg.add_edge(self._build_edge_from_gremlin(edata))
        except Exception as e:
            print(f"边分页加载失败，回退到全量加载（原因: {e}）")
            edges_result = self.execute_query(
                "g.E().project('id', 'label', 'from', 'to', 'properties').by(id()).by(label()).by(outV().id()).by(inV().id()).by(valueMap())"
            )
            for edata in edges_result:
                cpg.add_edge(self._build_edge_from_gremlin(edata))

        print(f"已加载 {len(cpg.edges)} 条边")
        print(f"CPG加载完成: {cpg.size()[0]} 个节点, {cpg.size()[1]} 条边")
        
        return cpg
    
    def load_from_config(self, config_path: str) -> CPG:
        """
        从配置文件加载CPG
        
        Args:
            config_path: C2Graph配置文件路径
            
        Returns:
            CPG对象
        """
        with open(config_path, 'r') as f:
            config = json.load(f)
        
        # 更新连接信息
        if "host" in config:
            self.host = config["host"]
        if "port" in config:
            self.port = config["port"]
        
        self.url = f"ws://{self.host}:{self.port}/gremlin"
        
        # 重新连接
        if self.client:
            self.close()
        
        return self.load_cpg()
    
    def __enter__(self):
        """上下文管理器支持"""
        self.connect()
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """上下文管理器支持"""
        self.close()

