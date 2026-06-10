from langchain.chat_models import BaseChatModel
from configs import designer_config
from langchain_openai import ChatOpenAI

def create_chat_completion() -> BaseChatModel:
    """
    创建一个 ChatCompletion 实例
    """
    return ChatOpenAI(
        api_key=designer_config.COMPLETION_API_KEY,
        base_url=designer_config.COMPLETION_API_BASE_URL,
        model=designer_config.COMPLETION_MODEL,
        max_tokens=designer_config.COMPLETION_MAX_TOKEN if designer_config.COMPLETION_MAX_TOKEN>0 else None,
        temperature=designer_config.COMPLETION_TEMPERATURE,
        streaming=designer_config.COMPLETION_STREAMING,
        extra_body={
            "chat_template_kwargs": {
                "enable_thinking": designer_config.COMPLETION_ENABLE_THINKING
            }
        }
    )