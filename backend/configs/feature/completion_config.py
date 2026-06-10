from pydantic import Field
from pydantic_settings import BaseSettings

class CompletionConfig(BaseSettings):

    COMPLETION_API_KEY: str = Field(
        description="Completion API key",
        default="",
    )

    COMPLETION_API_BASE_URL: str = Field(
        description="Completion API base URL",
        default="",
    )

    COMPLETION_MODEL: str = Field(
        description="Completion model",
        default="",
    )

    COMPLETION_ENABLE_THINKING: bool = Field(
        description="Enable or disable thinking for completion",
        default=False,
    )

    COMPLETION_TEMPERATURE: float = Field(
        description="Temperature for completion",
        default=0.7,
    )

    COMPLETION_MAX_TOKEN: int = Field(
        description="Max token for completion",
        default=1024,
    )

    COMPLETION_STREAMING: bool = Field(
        description="Enable or disable streaming for completion",
        default=False,
    )