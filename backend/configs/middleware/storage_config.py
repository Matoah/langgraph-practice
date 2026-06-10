from pydantic import Field, computed_field
from pydantic_settings import BaseSettings
from typing import Literal
from pathlib import Path

class StorageConfig(BaseSettings):
    STORAGE_TYPE: Literal[
        "opendal",
        "local",
    ] = Field(
        description="存储类型."
        " 选项: 'opendal', '(deprecated) local', 's3', 'aliyun-oss', 'azure-blob', 'baidu-obs', 'google-storage', "
        "'huawei-obs', 'oci-storage', 'tencent-cos', 'volcengine-tos', 'supabase'. 默认值为 'opendal'.",
        default="opendal",
    )

    STORAGE_LOCAL_PATH: str = Field(
        description="本地存储路径.",
        default=".storage",
        deprecated=True,
    )

    @computed_field
    def local_storage_path(self) -> Path:
        """本地存储路径"""
        return Path(self.STORAGE_LOCAL_PATH)
