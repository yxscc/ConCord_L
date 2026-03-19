"""
Gremlin Server CPG 加载器

从 Gremlin Server 读取 C2Graph 生成的 CPG 数据
"""

import json
import requests
from typing import Optional, Dict, List
from concord.cpg import CPG, Node, Edge


class GremlinLoader:
    """
    从 Gremlin Server 加载 CPG
    
    使用 HTTP REST API 与 Gremlin Server 通信
    """
    
    def __init__(self, host: str = "localhost", port: int = 8182):
        """
        初始化 Gremlin 客户端
        
        Args:
            host: Gremlin Server 主机地址
            port: Gremlin Server 端口
        """
        self.host = host
        self.port = port
        self.base_url = f"http://{host}:{port}"
    
    def execute_query(self, gremlin_script: str) -> dict:
        """
        执行 Gremlin 查询
        
        Args:
            gremlin_script: Gremlin 查询脚本
            
        Returns:
            JSON 响应
        """
        url = self.base_url
        payload = {"gremlin": gremlin_script}
        headers = {"Content-Type": "application/json"}
        
        # 禁用代理
        proxies = {
            "http": None,
            "https": None,
        }
        
        try:
            response = requests.post(url, json=payload, headers=headers, timeout=30, proxies=proxies)
            if response.status_code != 200:
                print(f"Gremlin Server 响应状态码: {response.status_code}")
                print(f"响应内容: {response.text[:200]}")
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Gremlin 请求失败详情: {e}")
            print(f"URL: {url}")
            print(f"Payload: {payload}")
            raise ConnectionError(f"Failed to execute Gremlin query: {e}")
    
    def test_connection(self) -> bool:
        """测试与 Gremlin Server 的连接"""
        try:
            result = self.execute_query("g.V().limit(1).count()")
            return True
        except Exception as e:
            print(f"Connection test failed: {e}")
            return False
    
    def get_node_count(self) -> int:
        """获取节点数量"""
        result = self.execute_query("g.V().count()")
        if result and "result" in result and "data" in result["result"]:
            data = result["result"]["data"]
            if data:
                return data[0]
        return 0
    
    def get_edge_count(self) -> int:
        """获取边数量"""
        result = self.execute_query("g.E().count()")
        if result and "result" in result and "data" in result["result"]:
            data = result["result"]["data"]
            if data:
                return data[0]
        return 0
    
    def load_cpg(self) -> CPG:
        """
        从 Gremlin Server 加载完整的 CPG
        
        Returns:
            CPG 对象
        """
        print("Loading CPG from Gremlin Server...")
        
        # 创建 CPG
        cpg = CPG()
        
        # 加载所有节点
        print("Loading nodes...")
        nodes_result = self.execute_query("g.V().project('id', 'label', 'properties').by(id()).by(label()).by(valueMap())")
        
        if "result" in nodes_result and "data" in nodes_result["result"]:
            for node_data in nodes_result["result"]["data"]:
                node_id = str(node_data["id"])
                node_type = node_data["label"]
                properties = node_data["properties"]
                
                # 提取签名
                signature = ""
                if "signature" in properties:
                    sig_list = properties["signature"]
                    if sig_list:
                        signature = sig_list[0]
                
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
        
        # 加载所有边
        print("Loading edges...")
        edges_result = self.execute_query("g.E().project('id', 'label', 'from', 'to', 'properties').by(id()).by(label()).by(outV().id()).by(inV().id()).by(valueMap())")
        
        if "result" in edges_result and "data" in edges_result["result"]:
            for edge_data in edges_result["result"]["data"]:
                edge_id = str(edge_data["id"])
                edge_type = edge_data["label"]
                from_id = str(edge_data["from"])
                to_id = str(edge_data["to"])
                
                # 创建边
                edge = Edge(
                    id=edge_id,
                    from_node_id=from_id,
                    to_node_id=to_id,
                    edge_type=edge_type
                )
                cpg.add_edge(edge)
        
        print(f"Loaded CPG: {cpg.size()[0]} nodes, {cpg.size()[1]} edges")
        return cpg
    
    def load_from_config(self, config_path: str) -> CPG:
        """
        从配置文件加载 CPG
        
        Args:
            config_path: C2Graph 配置文件路径
            
        Returns:
            CPG 对象
        """
        with open(config_path, 'r') as f:
            config = json.load(f)
        
        # 更新连接信息
        if "host" in config:
            self.host = config["host"]
        if "port" in config:
            self.port = config["port"]
        
        self.base_url = f"http://{self.host}:{self.port}"
        
        return self.load_cpg()
