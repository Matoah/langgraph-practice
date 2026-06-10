from graphs.lead_graph.state.lead_state import LeadState
from graphs.subgraph.index import create_subgraph

async def subgraph_node(state: LeadState):
    """调用子图并处理其流式输出"""
    print("[subgraph_node] Calling subgraph...")

    # 注：子图的流式输出会自动通过父图的 .astream(stream_mode="values", subgraphs=True) 透传
    sub = create_subgraph()

    # 执行子图并获取结果（简化处理）
    final_state = await sub.ainvoke(
        {"messages": []},
        config={"configurable": {"thread_id": "subthread"}}
    )

    return {
        "subgraph_result": final_state["messages"][-1]["content"],
        "messages": final_state["messages"]
    }