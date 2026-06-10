from graphs.lead_graph.state.lead_state import LeadState, UserMessage
from utils.string_utils import new_uuid

async def record_message(state: LeadState):
    """记录消息节点"""
    user_query = state.query
    return {"messages": state.messages + [UserMessage(id=new_uuid(), content=user_query)]}
