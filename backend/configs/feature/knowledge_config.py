from pydantic_settings import BaseSettings
from pydantic import Field


class KnowledgeConfig(BaseSettings):
    KNOWLEDGE_HOST: str = Field(
        description="知识库主机",
        default="",
    )

    KNOWLEDGE_BASE_URI: str = Field(
        description="知识库基础URI",
        default="",
    )

    KNOWLEDGE_API_KEY: str = Field(
        description="知识库 API key",
        default="",
    )

    KNOWLEDGE_DATASET: str = Field(
        description="知识库数据集",
        default="",
    )

    KNOWLEDGE_SPECIFICATION_WORKFLOW_API_KEY: str = Field(
        description="知识库规范工作流API key",
        default="",
    )

    # KNOWLEDGE_DATASET_ID: str = Field(
    #     description="Knowledge库数据集ID",
    #     default="",
    # )

    KNOWLEDGE_STANDARDLIBRARY_TAG_ID: str = Field(
        description="标准规范库标签ID（用于Dify API tag_ids参数）",
        default="",
    )

    KNOWLEDGE_METHODLIBRARY_TAG_ID: str = Field(
        description="工艺工法库标签ID（用于Dify API tag_ids参数）",
        default="",
    )

    KNOWLEDGE_MIN_TOKEN_COUNT: int = Field(
        description="知识库分段最小token数",
        default=50,
    )

    KNOWLEDGE_TOKEN_COUNT: int = Field(
        description="知识库分段token数",
        default=600,
    )

    KNOWLEDGE_MAX_TOKEN_COUNT: int = Field(
        description="知识库分段最大token数",
        default=800,
    )

    KNOWLEDGE_TOP_K: int = Field(
        description="Knowledge库Top-K",
        default=10,
    )

    KNOWLEDGE_USER_ID: str = Field(
        description="Knowledge库用户ID",
        default="abc-123",
    )

    KNOWLEDGE_WORKFLOW_API_KEY: str = Field(
        description="Knowledge库工作流API key",
        default="",
    )

    KNOWLEDGE_QUERY_API_KEY: str = Field(
        description="Knowledge库查询器API key",
        default="",
    )
