from pydantic import Field
from pydantic_settings import BaseSettings


class RabbitMQConfig(BaseSettings):
    RABBITMQ_HOST: str = Field(
        description="RabbitMQ 主机地址。",
        default="",
    )
    RABBITMQ_PORT: int = Field(
        description="RabbitMQ 端口号。",
        default=5672,
    )
    RABBITMQ_USERNAME: str = Field(
        description="RabbitMQ 用户名。",
        default="",
    )
    RABBITMQ_PASSWORD: str = Field(
        description="RabbitMQ 密码。",
        default="",
    )
    RABBITMQ_VIRTUAL_HOST: str = Field(
        description="RabbitMQ 虚拟主机。",
        default="/",
    )