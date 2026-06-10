from pydantic import PositiveInt, Field
from pydantic_settings import BaseSettings

class AccountConfig(BaseSettings):
    ACCOUNT_DELETION_TOKEN_EXPIRY_MINUTES: PositiveInt = Field(
        description="账号删除令牌过期时间（单位：分钟）。",
        default=5,
    )

    EDUCATION_ENABLED: bool = Field(
        description="是否开启教育身份。",
        default=False,
    )