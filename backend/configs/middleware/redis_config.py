from pydantic import Field
from pydantic_settings import BaseSettings


class RedisConfig(BaseSettings):
    """Redis 配置（分散字段，便于部署运维）"""

    REDIS_HOST: str = Field(
        description="Redis 主机地址",
        default="localhost",
    )

    REDIS_PORT: int = Field(
        description="Redis 端口",
        default=6379,
    )

    REDIS_PASSWORD: str = Field(
        description="Redis 密码（无密码留空）",
        default="",
    )

    REDIS_DB: int = Field(
        description="Redis 默认数据库编号（Web/SocketIO 使用）",
        default=0,
    )

    REDIS_CELERY_BROKER_DB: int = Field(
        description="Celery Broker 使用的 Redis 数据库编号",
        default=1,
    )

    REDIS_USE_SSL: bool = Field(
        description="是否使用 SSL 连接 Redis",
        default=False,
    )

    @property
    def REDIS_URL(self) -> str:
        """向后兼容：自动拼接为标准 Redis URL"""
        scheme = "rediss" if self.REDIS_USE_SSL else "redis"
        auth = f":{self.REDIS_PASSWORD}@" if self.REDIS_PASSWORD else ""
        return f"{scheme}://{auth}{self.REDIS_HOST}:{self.REDIS_PORT}/{self.REDIS_DB}"

    @property
    def REDIS_CELERY_BROKER_URL(self) -> str:
        """自动生成 Celery Broker URL"""
        scheme = "rediss" if self.REDIS_USE_SSL else "redis"
        auth = f":{self.REDIS_PASSWORD}@" if self.REDIS_PASSWORD else ""
        return f"{scheme}://{auth}{self.REDIS_HOST}:{self.REDIS_PORT}/{self.REDIS_CELERY_BROKER_DB}"
