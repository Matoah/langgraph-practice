from pydantic_settings import BaseSettings
from pydantic import PositiveInt, Field


class DatasetConfig(BaseSettings):
    """
    数据集管理配置项
    """

    PLAN_SANDBOX_CLEAN_DAY_SETTING: PositiveInt = Field(
        description="沙箱计划集清理间隔（单位：天）。",
        default=30,
    )

    PLAN_PRO_CLEAN_DAY_SETTING: PositiveInt = Field(
        description="专业计划集清理间隔（单位：天）。",
        default=7,
    )

    DATASET_OPERATOR_ENABLED: bool = Field(
        description="是否开启数据集操作功能。",
        default=False,
    )

    TIDB_SERVERLESS_NUMBER: PositiveInt = Field(
        description="TiDB 无服务器集群数量。",
        default=500,
    )

    CREATE_TIDB_SERVICE_JOB_ENABLED: bool = Field(
        description="是否开启创建 TiDB 服务作业。",
        default=False,
    )

    PLAN_SANDBOX_CLEAN_MESSAGE_DAY_SETTING: PositiveInt = Field(
        description="沙箱计划集消息清理间隔（单位：天）。",
        default=30,
    )
