from graphs.lead_graph.state.lead_state import LeadState

def after_gatekeeper_route(state: LeadState) -> str:
    """门卫后路由：不相关 → reject，同步阶段 → complete，有文件 → mineru，无文件 → intent_detect"""
    if not state.is_related:
        return "reject"
    if state.file_ids:
        return "mineru"
    return "stage_check"
