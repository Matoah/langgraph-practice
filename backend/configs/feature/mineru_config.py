from pydantic_settings import BaseSettings
from pydantic import Field


class MineruConfig(BaseSettings):

    MINERU_SERVICE_API_URL: str = Field(
        description="Mineru 服务 API URL。",
        default="https://mineru.net/api/v4",
    )
    MINERU_SERVICE_API_KEY: str = Field(
        description="Mineru 服务在线 API 密钥。",
        default="",
    )
    MINERU_SERVICE_ONLINE_URL: str = Field(
        description="Mineru 服务在线 URL。",
        default="https://mineru.net",
    )