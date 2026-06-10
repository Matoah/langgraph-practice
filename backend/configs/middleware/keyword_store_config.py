from pydantic import Field
from pydantic_settings import BaseSettings

class KeywordStoreConfig(BaseSettings):
    KEYWORD_STORE: str = Field(
        description="关键词存储方法."
        " 默认值为 'jieba', 一个中文文本分割库.",
        default="jieba",
    )