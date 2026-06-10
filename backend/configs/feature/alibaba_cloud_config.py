from pydantic_settings import BaseSettings
from pydantic import Field


class AlibabaCloudConfig(BaseSettings):
    ALIBABA_CLOUD_ACCESS_KEY_ID: str = Field(
        description="Access Key ID。",
        default="",
    )
    ALIBABA_CLOUD_ACCESS_KEY_SECRET: str = Field(
        description="Access Key Secret。",
        default="",
    )
    ALIBABA_CLOUD_SMS_SIGN_NAME: str = Field(
        description="SMS 签名名称。",
        default="",
    )
    ALIBABA_CLOUD_SMS_TEMPLATE_CODE: str = Field(
        description="SMS 模板代码。",
        default="",
    )