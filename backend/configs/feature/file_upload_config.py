from pydantic import Field
from pydantic_settings import BaseSettings
from pydantic import NonNegativeInt, PositiveInt

class FileUploadConfig(BaseSettings):
    """
    文件上传配置项
    """

    UPLOAD_FILE_SIZE_LIMIT: NonNegativeInt = Field(
        description="最大上传文件大小（单位：MB）。",
        default=15,
    )

    UPLOAD_FILE_BATCH_LIMIT: NonNegativeInt = Field(
        description="最大上传文件数量。",
        default=5,
    )

    UPLOAD_IMAGE_FILE_SIZE_LIMIT: NonNegativeInt = Field(
        description="最大上传图片文件大小（单位：MB）。",
        default=10,
    )

    UPLOAD_VIDEO_FILE_SIZE_LIMIT: NonNegativeInt = Field(
        description="最大上传视频文件大小（单位：MB）。",
        default=100,
    )

    UPLOAD_AUDIO_FILE_SIZE_LIMIT: NonNegativeInt = Field(
        description="最大上传音频文件大小（单位：MB）。",
        default=50,
    )

    BATCH_UPLOAD_LIMIT: NonNegativeInt = Field(
        description="最大批量上传文件数量。",
        default=20,
    )

    WORKFLOW_FILE_UPLOAD_LIMIT: PositiveInt = Field(
        description="最大工作流上传文件数量。",
        default=10,
    )