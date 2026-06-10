from graphs.subgraph.state.subgraph_state import SubgraphState
from graphs.subgraph.nodes.subgraph_llm_node import subgraph_llm_node
from langgraph.graph import StateGraph, START
from services.checkpoint_manager import get_checkpointer


def create_subgraph():
    builder = StateGraph(SubgraphState)
    builder.add_node("sub_llm", subgraph_llm_node)
    builder.add_edge(START, "sub_llm")
    return builder.compile(checkpointer=get_checkpointer())