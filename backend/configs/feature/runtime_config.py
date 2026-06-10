from pydantic import Field
from pydantic_settings import BaseSettings


class RuntimeConfig(BaseSettings):
    """运行时配置"""

    RUNTIME_MODE: str = Field(
        description="运行模式。",
        default="production",
    )