from pydantic_settings import BaseSettings
from pydantic import Field


class EndpointConfig(BaseSettings):
    """
    应用端点配置项
    """

    CONSOLE_API_URL: str = Field(
        description="控制台 API 基础 URL。",
        default="",
    )

    CONSOLE_WEB_URL: str = Field(
        description="控制台 Web URL。",
        default="",
    )

    SERVICE_API_URL: str = Field(
        description="服务 API URL。",
        default="",
    )

    APP_WEB_URL: str = Field(
        description="应用 Web URL。",
        default="",
    )

    ENDPOINT_URL_TEMPLATE: str = Field(
        description="端点插件 URL 模板。",
        default="http://localhost:5004/e/{hook_id}",
    )

    ANNOTATION_APP_KEY: str = Field(
        description="注释应用 API 密钥。",
        default="",
    )
    ANNOTATION_TENANT_ID: str = Field(
        description="注释应用租户 ID。",
        default="",
    )
    ANNOTATION_UPDATED_BY: str = Field(
        description="注释应用更新人。",
        default="",
    )

    TONGJI_SERVICE_API_URL: str = Field(
        description="统计服务 API URL。",
        default="",
    )
    TONGJI_USER_NAME: str = Field(
        description="统计服务用户名",
        default="",
    )
    TONGJI_USER_PASSWORD: str = Field(
        description="统计服务密码。",
        default="",
    )
    TONGJI_WEBSITE_ID: str = Field(
        description="统计服务网站 ID。",
        default="",
    )
    TONGJI_DATABASE_URL: str = Field(
        description="统计服务数据库连接地址。",
        default="",
    )
    DIFY_SERVICE_API_QA_SK: str = Field(
        description="Dify QA API 密钥。",
        default="",
    )

    DIFY_VL_API_SK: str = Field(
        description="Dify VL API 密钥。",
        default="",
    )
    DIFY_PUSH_ROBOT_SK: str = Field(
        description="Dify 推送机器人 API 密钥。",
        default="",
    )

    # MinerU 缓存配置
    MINERU_CACHE_DIR: str = Field(
        description="MinerU 解析结果缓存目录。",
        default="./cache/mineru",
    )
    MINERU_CACHE_LOCK_TIMEOUT: int = Field(
        description="MinerU 缓存解析锁超时时间（秒）。",
        default=300,
    )
