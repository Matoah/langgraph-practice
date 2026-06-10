from graphs.lead_graph.state.lead_state import LeadState
from langgraph.graph.state import StateGraph
from graphs.lead_graph.nodes.record_message import record_message
from graphs.lead_graph.nodes.gatekeeper_node import gatekeeper_node
from graphs.lead_graph.nodes.main_llm_node import main_llm_node
from langgraph.graph import START, END

from graphs.lead_graph.routes.after_gatekeeper_route import after_gatekeeper_route
from services.checkpoint_manager import get_checkpointer

def _build_graph():
    """
    构建完整图，配置检查点用于中断恢复
    """
    builder = StateGraph(LeadState)

    # 添加节点
    builder.add_node("record_message", record_message)
    builder.add_node("gatekeeper", gatekeeper_node)
    builder.add_node("main_llm", main_llm_node)

    # 定义边
    builder.add_edge(START, "record_message")
    builder.add_edge("record_message", "gatekeeper")
    builder.add_conditional_edges("gatekeeper", after_gatekeeper_route, {
        "reject": END,
        "mineru": END,
        "stage_check": "main_llm",
    })

    # 编译图
    _graph = builder.compile(checkpointer=get_checkpointer())

    return _graph

# 延迟构建：checkpointer 在 FastAPI lifespan 中初始化后才可用
graph = None


def get_graph():
    """获取编译后的图实例（延迟初始化）"""
    global graph
    if graph is None:
        graph = _build_graph()
    return graph