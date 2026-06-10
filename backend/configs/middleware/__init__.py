from .celery_config import CeleryConfig
from .database_config import DatabaseConfig
from .keyword_store_config import KeywordStoreConfig
from .redis_config import RedisConfig
from .storage_config import StorageConfig


class MiddlewareConfig(
    # place the configs in alphabet order
    CeleryConfig,
    DatabaseConfig,
    KeywordStoreConfig,
    RedisConfig,
    # configs of storage and storage providers
    StorageConfig,
    #OpenDALStorageConfig,
):
    pass
