from pydantic_settings import BaseSettings
from pydantic import Field


class ModelLoadBalanceConfig(BaseSettings):
    """
    模型负载均衡和令牌计数配置项
    """

    MODEL_LB_ENABLED: bool = Field(
        description="是否开启模型负载均衡。",
        default=False,
    )

    PLUGIN_BASED_TOKEN_COUNTING_ENABLED: bool = Field(
        description="是否开启基于插件的令牌计数。如果禁用，令牌计数将返回 0。",
        default=False,
    )