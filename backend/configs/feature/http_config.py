from pydantic import Field
from pydantic_settings import BaseSettings
from pydantic import computed_field, PositiveInt, AliasChoices, PositiveFloat
from typing import Optional, Annotated

class HttpConfig(BaseSettings):
    """
    HTTP-related configurations for the application
    """

    API_COMPRESSION_ENABLED: bool = Field(
        description="是否开启 HTTP 响应的 gzip 压缩。",
        default=False,
    )

    inner_CONSOLE_CORS_ALLOW_ORIGINS: str = Field(
        description="允许的 CORS 域列表，逗号分隔。",
        validation_alias=AliasChoices("CONSOLE_CORS_ALLOW_ORIGINS", "CONSOLE_WEB_URL"),
        default="",
    )

    @computed_field
    def CONSOLE_CORS_ALLOW_ORIGINS(self) -> list[str]:
        return self.inner_CONSOLE_CORS_ALLOW_ORIGINS.split(",")

    inner_WEB_API_CORS_ALLOW_ORIGINS: str = Field(
        description="",
        validation_alias=AliasChoices("WEB_API_CORS_ALLOW_ORIGINS"),
        default="*",
    )

    @computed_field
    def WEB_API_CORS_ALLOW_ORIGINS(self) -> list[str]:
        return self.inner_WEB_API_CORS_ALLOW_ORIGINS.split(",")

    HTTP_REQUEST_MAX_CONNECT_TIMEOUT: Annotated[
        PositiveInt,
        Field(
            ge=10, description="Maximum connection timeout in seconds for HTTP requests"
        ),
    ] = 10

    HTTP_REQUEST_MAX_READ_TIMEOUT: Annotated[
        PositiveInt,
        Field(ge=60, description="Maximum read timeout in seconds for HTTP requests"),
    ] = 60

    HTTP_REQUEST_MAX_WRITE_TIMEOUT: Annotated[
        PositiveInt,
        Field(ge=10, description="Maximum write timeout in seconds for HTTP requests"),
    ] = 20

    HTTP_REQUEST_NODE_MAX_BINARY_SIZE: PositiveInt = Field(
        description="最大二进制数据大小（单位：字节）。",
        default=10 * 1024 * 1024,
    )

    HTTP_REQUEST_NODE_MAX_TEXT_SIZE: PositiveInt = Field(
        description="最大文本数据大小（单位：字节）。",
        default=1 * 1024 * 1024,
    )

    HTTP_REQUEST_NODE_SSL_VERIFY: bool = Field(
        description="是否开启 HTTP 请求的 SSL 验证。",
        default=True,
    )

    SSRF_DEFAULT_MAX_RETRIES: PositiveInt = Field(
        description="默认重试次数。",
        default=3,
    )

    SSRF_PROXY_ALL_URL: Optional[str] = Field(
        description="用于防止 SSRF 攻击的 HTTP 请求代理 URL。",
        default=None,
    )

    SSRF_PROXY_HTTP_URL: Optional[str] = Field(
        description="用于防止 SSRF 攻击的 HTTP 请求代理 URL。",
        default=None,
    )

    SSRF_PROXY_HTTPS_URL: Optional[str] = Field(
        description="用于防止 SSRF 攻击的 HTTPS 请求代理 URL。",
        default=None,
    )

    SSRF_DEFAULT_TIME_OUT: PositiveFloat = Field(
        description="默认超时时间。",
        default=5,
    )

    SSRF_DEFAULT_CONNECT_TIME_OUT: PositiveFloat = Field(
        description="默认连接超时时间。",
        default=5,
    )

    SSRF_DEFAULT_READ_TIME_OUT: PositiveFloat = Field(
        description="默认读取超时时间。",
        default=5,
    )

    SSRF_DEFAULT_WRITE_TIME_OUT: PositiveFloat = Field(
        description="默认写入超时时间。",
        default=5,
    )

    RESPECT_XFORWARD_HEADERS_ENABLED: bool = Field(
        description="是否开启处理 X-Forwarded-For, X-Forwarded-Proto, and X-Forwarded-Port 头。",
        default=False,
    )