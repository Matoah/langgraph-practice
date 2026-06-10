from typing import Optional
from pydantic_settings import BaseSettings
from pydantic import Field, PositiveInt

class SecurityConfig(BaseSettings):
    """
    应用安全配置项
    """

    SECRET_KEY: str = Field(
        description="会话 cookie 签名密钥。"
                    "建议使用 `openssl rand -base64 42` 生成。",
        default="",
    )

    RESET_PASSWORD_TOKEN_EXPIRY_MINUTES: PositiveInt = Field(
        description="密码重置令牌过期时间（单位：分钟）。",
        default=5,
    )

    LOGIN_DISABLED: bool = Field(
        description="是否禁用登录检查。",
        default=False,
    )

    ADMIN_API_KEY_ENABLE: bool = Field(
        description="是否开启管理员 API 密钥认证。",
        default=False,
    )

    ADMIN_API_KEY: Optional[str] = Field(
        description="管理员 API 密钥。",
        default=None,
    )