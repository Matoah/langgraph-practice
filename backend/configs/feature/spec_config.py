from pydantic_settings import BaseSettings
from pydantic import Field
from neo4j import GraphDatabase
from typing import Optional

SINGLETON_GRAPH_INSTANCE = None


class _ResultWrapper:
    """neo4j 官方驱动结果包装器，提供与原来 py2neo 兼容的 .data() 接口"""

    def __init__(self, records):
        self._records = records

    def data(self):
        """返回 list[dict] 格式的查询结果"""
        return [record.data() for record in self._records]


class _SpecGraph:
    """neo4j 官方驱动轻量包装"""

    def __init__(self, uri, auth, database=None):
        self._driver = GraphDatabase.driver(uri, auth=auth)
        self._database = database

    def run(self, cypher, **params):
        records, _, _ = self._driver.execute_query(
            cypher, params, database_=self._database
        )
        return _ResultWrapper(records)


class SpecConfig(BaseSettings):
    """标准规范配置"""

    SPEC_NEO4J_URI: str = Field(description="Neo4j数据库URI")

    SPEC_NEO4J_USERNAME: str = Field(description="Neo4j数据库用户名")

    SPEC_NEO4J_PASSWORD: Optional[str] = Field(description="Neo4j数据库密码", default=None)

    SPEC_NEO4J_DATABASE: Optional[str] = Field(description="Neo4j数据库名称", default=None)

    SPEC_WORKFLOW_API_KEY: str = Field(description="标准规范工作流API密钥")

    def get_spec_graph(self):
        """获取标准规范图数据库连接"""
        global SINGLETON_GRAPH_INSTANCE
        if SINGLETON_GRAPH_INSTANCE is None:
            auth = (self.SPEC_NEO4J_USERNAME, self.SPEC_NEO4J_PASSWORD)
            SINGLETON_GRAPH_INSTANCE = _SpecGraph(
                uri=self.SPEC_NEO4J_URI,
                auth=auth,
                database=self.SPEC_NEO4J_DATABASE or None,
            )
        return SINGLETON_GRAPH_INSTANCE
