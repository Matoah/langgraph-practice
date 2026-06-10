from pydantic_settings import BaseSettings
from pydantic import Field, PositiveInt, PositiveFloat
from typing import Optional


class AuthConfig(BaseSettings):
    """
    身份认证配置项
    """

    OAUTH_REDIRECT_PATH: str = Field(
        description="用于 OAuth 认证回调的重定向路径。",
        default="/console/api/oauth/authorize",
    )

    GITHUB_CLIENT_ID: Optional[str] = Field(
        description="GitHub OAuth client ID。",
        default=None,
    )

    GITHUB_CLIENT_SECRET: Optional[str] = Field(
        description="GitHub OAuth client secret。",
        default=None,
    )

    GOOGLE_CLIENT_ID: Optional[str] = Field(
        description="Google OAuth client ID。",
        default=None,
    )

    GOOGLE_CLIENT_SECRET: Optional[str] = Field(
        description="Google OAuth client secret。",
        default=None,
    )

    ACCESS_TOKEN_EXPIRE_MINUTES: PositiveInt = Field(
        description="访问令牌过期时间（分钟）。",
        default=60,
    )

    REFRESH_TOKEN_EXPIRE_DAYS: PositiveFloat = Field(
        description="刷新令牌过期时间（天）。",
        default=30,
    )

    LOGIN_LOCKOUT_DURATION: PositiveInt = Field(
        description="用户在超过速率限制后必须等待的时间（秒）。",
        default=86400,
    )

    FORGOT_PASSWORD_LOCKOUT_DURATION: PositiveInt = Field(
        description="用户在超过速率限制后必须等待的时间（秒）。",
        default=86400,
    )