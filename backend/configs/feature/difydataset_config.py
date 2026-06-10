"""Dify 数据集/文档创建配置

用于 MinerU 流水线中文档创建的向量和重排模型配置。
"""

from pydantic_settings import BaseSettings
from pydantic import Field


class DifyDatasetConfig(BaseSettings):
    """Dify 数据集文档创建配置"""

    # ========== 向量模型配置 ==========
    DIFY_EMBEDDING_MODEL: str = Field(
        description="Embedding 模型名称",
        default="bge-large-zh-v1.5",
    )

    DIFY_EMBEDDING_MODEL_PROVIDER: str = Field(
        description="Embedding 模型提供商",
        default="langgenius/xinference/xinference",
    )

    # ========== 重排模型配置 ==========
    DIFY_RERANKING_MODEL_PROVIDER: str = Field(
        description="重排模型提供商",
        default="langgenius/xinference/xinference",
    )

    DIFY_RERANKING_MODEL_NAME: str = Field(
        description="重排模型名称",
        default="bge-reranker-large",
    )

    # ========== 检索模型配置 ==========
    DIFY_SEARCH_METHOD: str = Field(
        description="检索方法",
        default="hybrid_search",
    )

    DIFY_TOP_K: int = Field(
        description="检索 Top-K",
        default=10,
    )

    DIFY_SCORE_THRESHOLD_ENABLED: bool = Field(
        description="是否启用分数阈值",
        default=False,
    )

    # ========== 图片上传配置 ==========
    DIFY_IMAGE_UPLOAD_SK: str = Field(
        description="图片上传 API Secret Key（用于 Markdown 图片上传到 Dify）",
        default="",
    )
