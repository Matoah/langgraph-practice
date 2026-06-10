import json

from configs import designer_config
from pathlib import Path

from utils.string_utils import to_md5


def _get_llm_cache_path(system_prompt: str, user_prompt: str) -> Path:
    """获取LLM缓存路径"""
    return designer_config.local_storage_path / "llm" / f"{to_md5(system_prompt)}" / f"{to_md5(user_prompt)}.json"

def exists_llm_cache(system_prompt: str, user_prompt: str) -> bool:
    """检查是否存在LLM缓存"""
    path = _get_llm_cache_path(system_prompt, user_prompt)
    return path.exists()

def set_llm_cache(system_prompt: str, user_prompt: str, data: str):
    """缓存LLM结果"""
    path = _get_llm_cache_path(system_prompt, user_prompt)
    data = {
        "system_prompt": system_prompt,
        "user_prompt": user_prompt,
        "data": data
    }
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=4), encoding="utf-8")

def get_llm_cache(system_prompt: str, user_prompt: str) -> str | None:
    """获取LLM缓存"""
    path = _get_llm_cache_path(system_prompt, user_prompt)
    if not path.exists():
        return None
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
        return data.get("data", None)

