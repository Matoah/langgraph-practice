from pydantic import Field
from pydantic_settings import BaseSettings


class SpecVisualizationConfig(BaseSettings):
    SPEC_VISUALIZATION_NEO4J_URI: str = Field(description="SPEC_VISUALIZATION_NEO4J URI 地址", default="localhost:7474")

    SPEC_VISUALIZATION_NEO4J_USERNAME: str = Field(description="SPEC_VISUALIZATION_NEO4J 用户名", default="SPEC_VISUALIZATION_NEO4J")

    SPEC_VISUALIZATION_NEO4J_PASSWORD: str = Field(description="SPEC_VISUALIZATION_NEO4J 密码", default="SPEC_VISUALIZATION_NEO4J")

    SPEC_VISUALIZATION_NEO4J_DATABASE: str = Field(description="SPEC_VISUALIZATION_NEO4J 数据库名称", default="SPEC_VISUALIZATION_NEO4J")
