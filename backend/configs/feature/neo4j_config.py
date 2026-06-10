from pydantic import Field
from pydantic_settings import BaseSettings


class Neo4jConfig(BaseSettings):
    NEO4J_URI: str = Field(description="Neo4j URI 地址", default="localhost:7474")

    NEO4J_USERNAME: str = Field(description="Neo4j 用户名", default="neo4j")

    NEO4J_PASSWORD: str = Field(description="Neo4j 密码", default="neo4j")

    NEO4J_DATABASE: str = Field(description="Neo4j 数据库名称", default="neo4j")
