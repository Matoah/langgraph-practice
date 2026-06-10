from graphs.lead_graph.state.lead_state import LeadState, TextMessage
import json
from completions.gate_keeper import GateKeeperLLMCompletion
import logging
from utils.command_utils import is_system_command
from utils.string_utils import new_uuid

logger = logging.getLogger(__name__)


def gatekeeper_node(state: LeadState):
    """门卫检测——判断消息是否与公路工程施工组织设计相关"""

    query = state.query
    # 无文本查询（纯文件上传）默认放行
    if not query.strip() or query == "请开始生成施工组织设计" or is_system_command(state.task_id, query):
        return {"is_related": True}

    llm = GateKeeperLLMCompletion()
    try:
        response = llm.ask(query)
        result = json.loads(response.strip())
        is_related = result.get("is_related", True)
    except Exception:
        logger.exception("门卫 LLM 解析失败，默认放行")
        return {"is_related": True}

    friendly = "" if is_related else GateKeeperLLMCompletion.get_friendy_result()
    return {
        "is_related": is_related,
        "messages": state.messages + [TextMessage(id=new_uuid(), role="assistant", content=friendly)]
    }
