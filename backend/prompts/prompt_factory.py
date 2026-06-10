from enum import Enum
from pathlib import Path

class PromptType(str, Enum):
    """提示词类型"""

    TEMPLATE_KEYWORD = "template_keyword",

    TITLE_STRUCTURE = "title_structure",

    GATE_KEEPER = "gate_keeper",

    SECTION_GENERATE = "section_generate",

    SECTION_CONTENT_GENERATE = "section_content_generate",

    SECTION_REQUIREMENT_ANALYZE = "section_requirement_analyze",

    SECTION_MODIFY = "section_modify",

    QUERY_INTENT = "query_intent",

    REVIEW_INTENT = "review_intent",

    KEY_INFO_MANIFEST = "key_info_manifest",

    SPEC_SYMBOL = "spec_symbol",

    SPEC_TERM = "spec_term",

    SPEC_ANNOUNCEMENT = "spec_announcement",

    SPEC_FOREWORD = "spec_foreword",

    SPEC_NOTICE = "spec_notice",

    SPEC_TOC = "spec_toc",


PROMPT_CACHE = {}

def _get_prompt_path(prompt_type: PromptType) -> Path:
    """获取提示词文件路径"""
    return Path(__file__).parent / "defines" / f"{prompt_type.value}.md"

def get_prompt(prompt_type: PromptType)->str:
    """
    获取提示词
    :param prompt_type:
    :return:
    """
    if prompt_type not in PROMPT_CACHE:
        path = _get_prompt_path(prompt_type)
        if not path.exists():
            raise FileNotFoundError(f"提示词文件不存在: {path}")
        PROMPT_CACHE[prompt_type] = path.read_text(encoding="utf-8")
    return PROMPT_CACHE[prompt_type]
