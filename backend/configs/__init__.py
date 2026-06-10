from .feature import FeatureConfig
from .designer_config import DesignerConfig

designer_config = DesignerConfig()


class _DifyConfigProxy:
    """兼容层：为 knowledges/mineru 下的 popeline.py / call_mineru.py 提供 dify_config 接口。

    这些模块在独立上下文中开发，使用了不同的配置属性名。
    此代理将属性映射到 designer_config 的对应配置项，避免修改原始模块。
    """

    @property
    def MINERU_SERVICE_ONLINE_URL(self):
        return designer_config.MINERU_SERVICE_ONLINE_URL

    

    @property
    def MINERU_SERVICE_API_URL(self):
        return designer_config.MINERU_SERVICE_API_URL

    @property
    def DIFY_SERVICE_API_URL(self):
        # 优先使用 KNOWLEDGE_BASE_URI（完整 API 基础路径）
        return designer_config.KNOWLEDGE_HOST or designer_config.KNOWLEDGE_BASE_URI

    @property
    def DIFY_SERVICE_API_CHAT_SK(self):
        return designer_config.KNOWLEDGE_API_KEY

    @property
    def DIFY_DOCUMENT_API_SK(self):
        return designer_config.KNOWLEDGE_API_KEY


# 提供 dify_config 兼容对象，供已有代码导入
dify_config = _DifyConfigProxy()
