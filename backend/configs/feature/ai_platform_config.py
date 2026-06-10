from typing import Optional

from pydantic import Field
from pydantic_settings import BaseSettings


class AIPlatformConfig(BaseSettings):
    """AI 平台配置"""

    AI_PLATFORM_QA_HOST: Optional[str] = Field(description="AI 平台问答主机地址", default="https://ai.toone.com.cn/")
