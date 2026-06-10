from typing import Optional

from pydantic import Field
from pydantic_settings import BaseSettings


class BidAssistantConfig(BaseSettings):
    """
    评标助手配置
    """

    BID_ASSISTANT_HOST: Optional[str] = Field(description="评标助手主机地址", default="http://pb.t.vtoone.com:8080/base_agent/aiBidEvalAgent/evaluationReport")
