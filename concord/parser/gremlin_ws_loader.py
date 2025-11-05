"""
Gremlin Server CPG 加载器 (WebSocket版本)

使用gremlinpython通过WebSocket连接到Gremlin Server
与C2Graph使用相同的连接方式
"""

from gremlin_python.driver import client, serializer
from typing import Optional
from concord.cpg import CPG, Node, Edge
import json


class GremlinWebSocketLoader:
    """
    通过WebSocket从Gremlin Server加载CPG
    
    使用gremlinpython库，与C2Graph相同的连接方式
    """
    
    def __init__(self, host: str = "localhost", port: int = 7687):
        """
        初始化Gremlin WebSocket客户端
        
        Args:
            host: Gremlin Server 主机地址
            port: Gremlin Server WebSocket端口 (通常是7687或8182)
        """
        self.host = host
        self.port = port
        self.url = f"ws://{host}:{port}/gremlin"
        self.client = None
    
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
        
        # 加载所有节点
        print("加载节点...")
        nodes_query = "g.V().project('id', 'label', 'properties').by(id()).by(label()).by(valueMap())"
        nodes_result = self.execute_query(nodes_query)
        
        for node_data in nodes_result:
            node_id = str(node_data['id'])
            node_type = node_data['label']
            properties = node_data['properties']
            
            # 提取签名（从code属性）
            signature = ""
            if 'code' in properties:
                code_list = properties['code']
                if code_list:
                    signature = code_list[0] if isinstance(code_list, list) else code_list
            
            # 构建属性字典
            node_properties = {}
            for key, value in properties.items():
                if value:
                    node_properties[key] = value[0] if isinstance(value, list) and len(value) > 0 else value
            
            # 创建节点
            node = Node(
                id=node_id,
                stmt_type=node_type,
                properties=node_properties,
                signature=signature
            )
            cpg.add_node(node)
        
        print(f"已加载 {len(cpg.nodes)} 个节点")
        
        # 加载所有边
        print("加载边...")
        edges_query = "g.E().project('id', 'label', 'from', 'to').by(id()).by(label()).by(outV().id()).by(inV().id())"
        edges_result = self.execute_query(edges_query)
        
        for edge_data in edges_result:
            edge_id = str(edge_data['id'])
            edge_type = edge_data['label']
            from_id = str(edge_data['from'])
            to_id = str(edge_data['to'])
            
            # 创建边
            edge = Edge(
                id=edge_id,
                from_node_id=from_id,
                to_node_id=to_id,
                edge_type=edge_type
            )
            cpg.add_edge(edge)
        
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

