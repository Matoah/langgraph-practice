from abc import ABC, abstractmethod
import time
from configs import designer_config
from langchain_core.messages import SystemMessage, HumanMessage
import logging
from utils.string_utils import try_parse_json_object
from completions.cache.llm_cache import exists_llm_cache, get_llm_cache, set_llm_cache
from typing import cast
from completions.completion_factory import create_chat_completion

logger = logging.getLogger(__name__)


class LLMCompletion(ABC):
    """LLM基类"""

    def __init__(self):
        self._client = create_chat_completion()

    @abstractmethod
    def _build_system_prompt(self):
        """构建系统提示"""
        raise NotImplementedError("子类必须实现_build_system_prompt方法")

    def _build_user_message(self, user_input: str) -> HumanMessage:
        """构建用户消息"""
        return HumanMessage(content=user_input)

    def _cache_enable(self) -> bool:
        """是否启用缓存"""
        return designer_config.RUNTIME_MODE == "development"

    def ask(self, user_input: str):
        """向大模型提问"""
        system_prompt = self._build_system_prompt()
        human_message = self._build_user_message(user_input)
        if self._cache_enable() and exists_llm_cache(system_prompt, user_input):
            logger.info("命中缓存，直接返回缓存结果")
            return get_llm_cache(system_prompt, user_input)
        messages = [SystemMessage(content=system_prompt), human_message]
        start_time = time.time()
        logger.debug(f"正在调用大模型，请稍候...")
        response = self._client.invoke(messages)
        logger.debug(f"大模型响应时间：{time.time() - start_time}秒")
        response_content = response.content
        if self._cache_enable():
            set_llm_cache(system_prompt, user_input, cast(str, response_content))
        return response_content


class JsonLLMCompletion[T](LLMCompletion):
    """JSON LLM大模型"""

    def __init__(self, max_retry: int = 3):
        super().__init__()
        self._max_retry = max_retry

    @abstractmethod
    def _get_json_schema(self) -> T:
        """获取JSON模式"""
        raise NotImplementedError("子类必须实现_get_json_schema方法")

    def ask(self, user_input: str) -> T:
        """向大模型提问，返回JSON对象"""
        system_prompt = self._build_system_prompt()
        error_msg = ""
        try_count = 0
        while try_count < self._max_retry:
            try:
                human_message = f"内容：\n{user_input}"
                if error_msg:
                    human_message += f"\n错误信息：\n{error_msg}"
                if self._cache_enable() and exists_llm_cache(system_prompt, human_message):
                    logger.info("命中缓存，直接返回缓存结果")
                    response_content = get_llm_cache(system_prompt, human_message)
                else:
                    messages = [SystemMessage(content=system_prompt), HumanMessage(content=human_message)]
                    start_time = time.time()
                    logger.info(f"正在调用大模型，请稍候...")
                    response = self._client.invoke(messages)
                    logger.info(f"大模型响应时间：{time.time() - start_time}秒")
                    response_content = response.content
                    if self._cache_enable():
                        set_llm_cache(system_prompt, human_message, cast(str, response_content))
                response_content, obj = try_parse_json_object(cast(str, response_content))
                logger.info(f"解析结果：{obj}")
                constructor = self._get_json_schema()
                if constructor is None:
                    return obj
                return constructor(**obj)
            except Exception as e:
                error_msg = str(e)
                try_count += 1
        return None
