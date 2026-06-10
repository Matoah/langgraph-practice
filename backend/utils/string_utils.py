import uuid
import json
import logging
import re
from json_repair import repair_json
import hashlib

logger = logging.getLogger(__name__)

def new_uuid() -> str:
    """生成UUID"""
    return str(uuid.uuid4().hex[:32])

def new_uuid_with_prefix(prefix: str) -> str:
    """生成UUID并添加前缀"""
    return f"{prefix}_{new_uuid()}"

def try_parse_json_object(text: str, verbose: bool = True) -> tuple[str, dict]:
    """
    尝试解析 JSON 字符串。

    Args
    ----
        text: str
            要解析的 JSON 字符串。
        verbose: bool, optional
            是否打印详细日志。默认值为 True。

    Returns
    -------
        生成器，生成解析后的 JSON 字符串和字典。
    """
    #是否以<think>开头
    if text.startswith("<think>"):
        #找到最后一个</think>位置
        text = text[len("<think>"):]
        try:
            index = text.rindex("</think>")
            text = text[index+8:]
        except ValueError:
            pass

    result = None
    try:
        result = json.loads(text)
    except json.JSONDecodeError:
        if verbose:
            logger.warning("解析json字符串失败，尝试修复")

    if result:
        return text, result

    pattern = r"\{(.*)\}"
    match = re.search(pattern, text, re.DOTALL)
    text = "{" + match.group(1) + "}" if match else text

    # Clean up json string.
    text = (
        text
        .replace("{{", "{")
        .replace("}}", "}")
        .replace('"[{', "[{")
        .replace('}]"', "}]")
        .replace("\\", "")
        .replace("\\n", "")
        .replace("\n", "")
        .replace("\r", "")
        .strip()
    )

    if text.startswith("```json"):
        text = text[len("```json"):]
    if text.endswith("```"):
        text = text[: len(text) - len("```")]

    try:
        result = json.loads(text)
    except json.JSONDecodeError:
        text = str(repair_json(json_str=text, return_objects=False))

        try:
            result = json.loads(text)
        except json.JSONDecodeError:
            if verbose:
                logger.exception("解析json字符串失败，json=%s", text)
            return text, {}
        else:
            if not isinstance(result, dict):
                if verbose:
                    logger.exception("解析json字符串失败，json=%s:", type(result))
                return text, {}
            return text, result
    else:
        return text, result

# 中文数字映射
_CHINESE_NUM_MAP = {
    1: "一", 2: "二", 3: "三", 4: "四", 5: "五",
    6: "六", 7: "七", 8: "八", 9: "九", 10: "十",
}

def to_chinese_number(n: int) -> str:
    """整数转中文计数数字（1-99）。"""
    if n <= 0:
        return str(n)
    if n <= 10:
        return _CHINESE_NUM_MAP.get(n, str(n))
    if n < 20:
        ones = n - 10
        return "十" + (_CHINESE_NUM_MAP[ones] if ones > 0 else "")
    if n < 100:
        tens = n // 10
        ones = n % 10
        result = _CHINESE_NUM_MAP[tens] + "十"
        if ones > 0:
            result += _CHINESE_NUM_MAP[ones]
        return result
    return str(n)

def to_roman(n: int) -> str:
    """整数转罗马数字（简化版，1-99）。"""
    if n <= 0:
        return str(n)
    values = [(50, "L"), (40, "XL"), (10, "X"), (9, "IX"),
              (5, "V"), (4, "IV"), (1, "I")]
    result = ""
    for v, s in values:
        while n >= v:
            result += s
            n -= v
    return result


def to_md5(content: str) -> str:
    """将字符串转换为MD5哈希值"""
    return hashlib.md5(content.encode(encoding="utf-8")).hexdigest()


def is_empty(s: str) -> bool:
    """判断字符串是否为空"""
    return s is None or not s.strip()

def is_chinese(char: str) -> bool:
    """判断单个字符是否为中文（基本区）"""
    if len(char) != 1:
        return False
    return 0x4E00 <= ord(char) <= 0x9FFF

