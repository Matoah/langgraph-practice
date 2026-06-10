from pydantic import Field, PositiveInt, NonNegativeInt, computed_field
from pydantic_settings import BaseSettings
from urllib.parse import quote_plus
import os
from typing import Any

class DatabaseConfig(BaseSettings):
    DB_HOST: str = Field(
        description="数据库主机名或IP地址.",
        default="localhost",
    )

    DB_PORT: PositiveInt = Field(
        description="数据库端口号.",
        default=5432,
    )

    DB_USERNAME: str = Field(
        description="数据库认证用户名.",
        default="postgres",
    )

    DB_PASSWORD: str = Field(
        description="数据库认证密码.",
        default="",
    )

    DB_DATABASE: str = Field(
        description="数据库名称.",
        default="construction_organization_designer",
    )

    DB_CHARSET: str = Field(
        description="数据库连接字符集.",
        default="",
    )

    DB_EXTRAS: str = Field(
        description="数据库连接额外参数.",
        default="",
    )

    SQLALCHEMY_DATABASE_URI_SCHEME: str = Field(
        description="数据库URI方案，用于SQLAlchemy连接.",
        default="postgresql",
    )

    @computed_field
    def SQLALCHEMY_DATABASE_URI(self) -> str:
        db_extras = (
            f"{self.DB_EXTRAS}&client_encoding={self.DB_CHARSET}" if self.DB_CHARSET else self.DB_EXTRAS
        ).strip("&")
        db_extras = f"?{db_extras}" if db_extras else ""
        return (
            f"{self.SQLALCHEMY_DATABASE_URI_SCHEME}://"
            f"{quote_plus(self.DB_USERNAME)}:{quote_plus(self.DB_PASSWORD)}@{self.DB_HOST}:{self.DB_PORT}/{self.DB_DATABASE}"
            f"{db_extras}"
        )

    SQLALCHEMY_POOL_SIZE: NonNegativeInt = Field(
        description="连接池最大连接数.",
        default=30,
    )

    SQLALCHEMY_MAX_OVERFLOW: NonNegativeInt = Field(
        description="连接池最大溢出连接数.",
        default=10,
    )

    SQLALCHEMY_POOL_RECYCLE: NonNegativeInt = Field(
        description="连接池自动回收时间.",
        default=3600,
    )

    SQLALCHEMY_POOL_PRE_PING: bool = Field(
        description="是否启用连接池预ping功能.",
        default=False,
    )

    SQLALCHEMY_ECHO: bool | str = Field(
        description="是否打印所有SQL语句.",
        default=False,
    )

    RETRIEVAL_SERVICE_EXECUTORS: NonNegativeInt = Field(
        description="检索服务进程数.",
        default=os.cpu_count(),
    )

    @computed_field
    def SQLALCHEMY_ENGINE_OPTIONS(self) -> dict[str, Any]:
        import json
        return {
            "pool_size": self.SQLALCHEMY_POOL_SIZE,
            "max_overflow": self.SQLALCHEMY_MAX_OVERFLOW,
            "pool_recycle": self.SQLALCHEMY_POOL_RECYCLE,
            "pool_pre_ping": self.SQLALCHEMY_POOL_PRE_PING,
            "connect_args": {"options": "-c timezone=UTC"},
            "json_serializer": lambda obj: json.dumps(obj, ensure_ascii=False),
            "json_deserializer": json.loads,
        }
