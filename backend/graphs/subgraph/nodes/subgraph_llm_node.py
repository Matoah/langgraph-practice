from graphs.subgraph.state.subgraph_state import SubgraphState
from langchain_core.messages import AIMessage

async def subgraph_llm_node(state: SubgraphState, config: dict) -> dict:
    """子图中的 LLM 节点，同样支持流式保存"""
    print("[subgraph] LLM streaming...")
    full_response = ""
    async for chunk in llm.astream([{"role": "user", "content": "Summarize the previous conversation."}]):
        if chunk.content:
            full_response += chunk.content
            # 也可以类似地更新子图检查点，但为了简洁，此处仅累积
    return {"messages": [AIMessage(content=full_response)]}