from typing import Optional
from pydantic_settings import BaseSettings
from pydantic import Field, PositiveInt


class LoggingConfig(BaseSettings):
    """
    生产级日志配置
    
    设计目标：
    1. 多进程安全（Web + Celery 分离）
    2. 结构化日志（JSON格式，便于ELK采集）
    3. 错误分离（ERROR级别单独文件，快速定位问题）
    4. 自动归档（按大小和时间轮转，防止磁盘打满）
    """

    # ===== 基础配置 =====
    LOG_LEVEL: str = Field(
        description="日志级别（DEBUG/INFO/WARNING/ERROR/CRITICAL）",
        default="INFO",
    )

    LOG_FORMAT: str = Field(
        description="日志格式：text 或 json",
        default="text",  # text: 人类可读, json: 机器可读
    )

    LOG_DIR: str = Field(
        description="日志根目录",
        default="./logs",
    )

    # ===== 应用日志（Web服务） =====
    LOG_APP_FILE: Optional[str] = Field(
        description="应用日志文件路径（相对LOG_DIR）",
        default="app.log",
    )

    LOG_APP_ERROR_FILE: Optional[str] = Field(
        description="应用错误日志文件路径",
        default="app.error.log",
    )

    # ===== Celery 日志 =====
    LOG_CELERY_WORKER_FILE: Optional[str] = Field(
        description="Celery Worker 日志文件路径",
        default="celery/worker.log",
    )

    LOG_CELERY_WORKER_ERROR_FILE: Optional[str] = Field(
        description="Celery Worker 错误日志文件路径",
        default="celery/worker.error.log",
    )

    LOG_CELERY_BEAT_FILE: Optional[str] = Field(
        description="Celery Beat 日志文件路径",
        default="celery/beat.log",
    )

    # ===== 日志轮转配置 =====
    LOG_FILE_MAX_SIZE: PositiveInt = Field(
        description="单个日志文件最大大小（MB）",
        default=50,
    )

    LOG_FILE_BACKUP_COUNT: PositiveInt = Field(
        description="日志文件备份数量（按大小轮转保留的数量）",
        default=10,
    )

    LOG_ARCHIVE_DAYS: PositiveInt = Field(
        description="日志归档保留天数",
        default=30,
    )

    # ===== 格式配置 =====
    LOG_TEXT_FORMAT: str = Field(
        description="文本格式日志模板",
        default="%(asctime)s.%(msecs)03d | %(levelname)-8s | %(req_id)s | %(name)s | %(filename)s:%(lineno)d | %(message)s",
    )

    LOG_DATEFORMAT: Optional[str] = Field(
        description="时间格式",
        default="%Y-%m-%d %H:%M:%S",
    )

    LOG_TZ: Optional[str] = Field(
        description="时区",
        default="Asia/Shanghai",
    )

    # ===== 控制台输出 =====
    LOG_CONSOLE: bool = Field(
        description="是否输出到控制台",
        default=True,
    )

    LOG_CONSOLE_LEVEL: str = Field(
        description="控制台日志级别",
        default="INFO",
    )
