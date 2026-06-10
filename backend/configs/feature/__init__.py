from .logging_config import LoggingConfig
from .knowledge_config import KnowledgeConfig
from .completion_config import CompletionConfig
from .login_config import LoginConfig
from .celery_beat_config import CeleryBeatConfig
from .security_config import SecurityConfig
from .http_config import HttpConfig
from .auth_config import AuthConfig
from .mail_config import MailConfig
from .file_access_config import FileAccessConfig
from .rag_etl_config import RagEtlConfig
from .file_upload_config import FileUploadConfig
from .endpoint_config import EndpointConfig
from .model_load_balance_config import ModelLoadBalanceConfig
from .dataset_config import DatasetConfig
from .account_config import AccountConfig
from .alibaba_cloud_config import AlibabaCloudConfig
from .rabbit_mq_config import RabbitMQConfig
from .neo4j_config import Neo4jConfig
from .mineru_config import MineruConfig
from .runtime_config import RuntimeConfig
from .spec_config import SpecConfig
from .spec_visualization_config import SpecVisualizationConfig
from .bid_assistant_config import BidAssistantConfig
from .ai_platform_config import AIPlatformConfig
from .difydataset_config import DifyDatasetConfig


class FeatureConfig(
    LoggingConfig,
    KnowledgeConfig,
    LoginConfig,
    CeleryBeatConfig,
    SecurityConfig,
    HttpConfig,
    AuthConfig,
    MailConfig,
    FileAccessConfig,
    EndpointConfig,
    RagEtlConfig,
    FileUploadConfig,
    ModelLoadBalanceConfig,
    DatasetConfig,
    AccountConfig,
    AlibabaCloudConfig,
    RabbitMQConfig,
    Neo4jConfig,
    CompletionConfig,
    MineruConfig,
    RuntimeConfig,
    SpecConfig,
    SpecVisualizationConfig,
    BidAssistantConfig,
    AIPlatformConfig,
    DifyDatasetConfig,
):
    pass
