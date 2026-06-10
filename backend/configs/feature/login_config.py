from pydantic_settings import BaseSettings
from pydantic import Field, PositiveInt

class LoginConfig(BaseSettings):
    ENABLE_EMAIL_CODE_LOGIN: bool = Field(
        description="是否开启邮箱验证码登录。",
        default=False,
    )
    ENABLE_EMAIL_PASSWORD_LOGIN: bool = Field(
        description="是否开启邮箱密码登录。",
        default=True,
    )
    ENABLE_SOCIAL_OAUTH_LOGIN: bool = Field(
        description="是否开启社交 OAuth 登录。",
        default=False,
    )
    EMAIL_CODE_LOGIN_TOKEN_EXPIRY_MINUTES: PositiveInt = Field(
        description="邮箱验证码登录令牌过期时间（单位：分钟）。",
        default=5,
    )
    ALLOW_REGISTER: bool = Field(
        description="是否开启注册。",
        default=False,
    )
    ALLOW_CREATE_WORKSPACE: bool = Field(
        description="是否开启创建工作空间。",
        default=False,
    )
