from pydantic import Field
from pydantic_settings import BaseSettings


class CeleryBeatConfig(BaseSettings):
    CELERY_BEAT_SCHEDULER_TIME: int = Field(
        description="Celery Beat 执行间隔（单位：天）。",
        default=1,
    )