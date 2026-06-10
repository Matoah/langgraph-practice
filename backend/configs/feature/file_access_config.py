from pydantic import Field
from pydantic_settings import BaseSettings
from pydantic import AliasChoices

class FileAccessConfig(BaseSettings):
    """
    文件访问配置项
    """

    FILES_URL: str = Field(
        description="文件访问基础 URL,"
                    " 用于前端显示和多模型输入。",
        validation_alias=AliasChoices("FILES_URL", "CONSOLE_API_URL"),
        alias_priority=1,
        default="",
    )



    FILES_ACCESS_TIMEOUT: int = Field(
        description="文件访问 URL 过期时间（秒）。",
        default=300,
    )