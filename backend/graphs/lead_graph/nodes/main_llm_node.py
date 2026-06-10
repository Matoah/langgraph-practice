from completions.completion_factory import create_chat_completion
from graphs.lead_graph.state.lead_state import LeadState, TextMessage
from graphs.lead_graph.state.lead_context import LeadContext
from langgraph.runtime import Runtime
from langchain_core.runnables.config import RunnableConfig

from utils.string_utils import new_uuid

_TOKEN_UPDATE_INTERVAL = 10  # 每 10 个 token 写一次检查点，降低数据库压力


async def main_llm_node(state: LeadState, runtime: Runtime[LeadContext], *, config: RunnableConfig):
    """
    使用 ChatOpenAI 进行流式生成。
    每 N 个 token 更新一次检查点，保证取消时大部分输出被保存。
    最终由 return 写入完整回复到检查点。
    """

    user_input = state.query

    llm_messages = [{"role": "user", "content": user_input}]
    if state.messages:
        history = []
        for msg in state.messages:
            history.append({"role": msg.role, "content": msg.content})
        llm_messages = history + llm_messages

    full_response = ""
    llm = create_chat_completion()
    pre_messages = state.messages
    message_id = new_uuid()
    token_count = 0

    async for chunk in llm.astream(llm_messages):
        if chunk.content:
            full_response += chunk.content
            token_count += 1
            if token_count % _TOKEN_UPDATE_INTERVAL == 0:
                await runtime.context.lead_graph.aupdate_state(
                    config,
                    {"messages": pre_messages + [
                        TextMessage(id=message_id, role="assistant", content=full_response)]},
                    as_node="main_llm",
                )

    new_messages = pre_messages + [TextMessage(id=message_id, role="assistant", content=full_response)]
    return {"messages": new_messages}
