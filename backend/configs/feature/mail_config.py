from pydantic_settings import BaseSettings
from pydantic import PositiveInt, Field
from typing import Optional


class MailConfig(BaseSettings):
    """
    电子邮箱配置项
    """

    MAIL_TYPE: Optional[str] = Field(
        description="邮箱服务提供商类型。",
        default=None,
    )

    MAIL_DEFAULT_SEND_FROM: Optional[str] = Field(
        description="默认发送邮箱地址。",
        default=None,
    )

    RESEND_API_KEY: Optional[str] = Field(
        description="Resend API 密钥。",
        default=None,
    )

    RESEND_API_URL: Optional[str] = Field(
        description="Resend API URL。",
        default=None,
    )

    SMTP_SERVER: Optional[str] = Field(
        description="SMTP 主机名。",
        default=None,
    )

    SMTP_PORT: Optional[int] = Field(
        description="SMTP 端口号。",
        default=465,
    )

    SMTP_USERNAME: Optional[str] = Field(
        description="SMTP 用户名。",
        default=None,
    )

    SMTP_PASSWORD: Optional[str] = Field(
        description="SMTP 密码。",
        default=None,
    )

    SMTP_USE_TLS: bool = Field(
        description="是否开启 SMTP TLS 加密。",
        default=False,
    )

    SMTP_OPPORTUNISTIC_TLS: bool = Field(
        description="是否开启机会 TLS 连接。",
        default=False,
    )

    EMAIL_SEND_IP_LIMIT_PER_MINUTE: PositiveInt = Field(
        description="每分钟允许发送的邮箱数量。",
        default=50,
    )