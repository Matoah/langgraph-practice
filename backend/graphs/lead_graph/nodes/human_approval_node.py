from graphs.lead_graph.state.lead_state import LeadState
from langgraph.types import interrupt

async def human_approval_node(state: LeadState):
    """
    人机协作节点：执行前需要人工审批
    实现方法：调用 interrupt() 并保存当前状态到检查点
    """
    print("[human_approval_node] Before approval, interrupt() called.")

    # 保存当前的已输出内容到检查点
    partial = state.get("partial_output", "")

    # 调用 interrupt()，参数会传送给客户端
    # 此函数的返回值来自 Command(resume=...)
    approved = interrupt({
        "action": "approval_required",
        "message": "Please approve the operation",
        "partial_output": partial
    })

    print(f"[human_approval_node] Approval received: {approved}")

    # 恢复执行后根据审批结果返回
    return {
        "approved": approved,
        "partial_output": state.get("partial_output", "")
    }