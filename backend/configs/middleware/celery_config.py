from .database_config import DatabaseConfig
from pydantic import Field, PositiveFloat, computed_field
from typing import Optional

class CeleryConfig(DatabaseConfig):
    CELERY_BACKEND: str = Field(
        description="后端存储Celery任务结果. Options: 'database', 'redis'.",
        default="database",
    )

    CELERY_BROKER_URL: Optional[str] = Field(
        description="Celery Broker URL（显式配置时优先使用，留空则自动从 Redis 基础配置生成）",
        default=None,
    )

    CELERY_USE_SENTINEL: Optional[bool] = Field(
        description="是否使用Redis Sentinel高可用.",
        default=False,
    )

    CELERY_SENTINEL_MASTER_NAME: Optional[str] = Field(
        description="Redis Sentinel主节点名称.",
        default=None,
    )

    CELERY_SENTINEL_SOCKET_TIMEOUT: Optional[PositiveFloat] = Field(
        description="Redis Sentinel套接字操作超时时间.",
        default=0.1,
    )

    CELERY_BROKER_CONNECTION_TIMEOUT: PositiveFloat = Field(
        description="Celery broker 连接超时时间（秒），避免 broker 不可达时无限阻塞.",
        default=10.0,
    )

    @computed_field
    def CELERY_RESULT_BACKEND(self) -> str | None:
        return (
            "db+{}".format(self.SQLALCHEMY_DATABASE_URI)
            if self.CELERY_BACKEND == "database"
            else self.CELERY_BROKER_URL
        )

    @property
    def BROKER_USE_SSL(self) -> bool:
        broker_url = self.CELERY_BROKER_URL
        return broker_url.startswith("rediss://") if broker_url else False
