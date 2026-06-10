from contextlib import asynccontextmanager
from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from sse_starlette.sse import EventSourceResponse
from langgraph_sdk import get_client
import json
import asyncio
from pathlib import Path
from graphs.lead_graph.index import get_graph
from graphs.lead_graph.state.lead_context import LeadContext
from langgraph.types import Command
from services.checkpoint_manager import init_checkpointer, close_checkpointer
from dotenv import load_dotenv
from langchain_core.runnables.config import RunnableConfig

load_dotenv()


@asynccontextmanager
async def lifespan(app: FastAPI):
    # 在 uvicorn 事件循环内初始化 checkpointer 及编译 graph
    await init_checkpointer()
    get_graph()  # 触发延迟编译
    yield
    await close_checkpointer()


app = FastAPI(lifespan=lifespan)

# 挂载前端静态文件目录
frontend_path = Path(__file__).resolve().parent.parent / "frontend"
# 用于存储运行的 thread_id 与 run_id 映射（简化版）
run_context = {}


# ===== SSE 流式响应端点 =====
@app.post("/chat/stream")
async def chat_stream(request: Request):
    """主接口：接收用户消息，返回 SSE 流"""
    data = await request.json()
    thread_id = data.get("thread_id")
    user_input = data.get("message", "")

    if not thread_id:
        import uuid
        thread_id = str(uuid.uuid4())
        run_context[thread_id] = {}

    async def event_generator():
        """生成 SSE 事件流"""
        graph = get_graph()
        config: RunnableConfig = {"configurable": {"thread_id": thread_id}}
        context = LeadContext(lead_graph=graph)
        try:
            async for event in graph.astream(
                    {"query": user_input, "task_id": thread_id},
                    config,
                    context=context,
                    stream_mode="messages",
                    subgraphs=True,
                    version="v2"
            ):
                # v2 事件格式: (namespace, stream_type, data)
                # messages 类型的 data 是 (message, metadata) 元组
                if isinstance(event, dict):
                    stream_type = event["type"]
                    data = event["data"]
                    if stream_type == "messages":
                        if isinstance(data, tuple) and len(data) == 2:
                            msg, _meta = data
                        else:
                            msg = data
                        if hasattr(msg, 'content') and msg.content:
                            yield json.dumps({
                                "type": "token",
                               "content": msg.content
                            })
                if isinstance(event, tuple) and len(event) >= 3:
                    _, stream_type, data = event
                    if stream_type == "messages":
                        if isinstance(data, tuple) and len(data) == 2:
                            msg, _meta = data
                        else:
                            msg = data
                        if hasattr(msg, 'content') and msg.content:
                            yield {
                                "event": "token",
                                "data": json.dumps({"content": msg.content}),
                            }
                # v1 fallback: (chunk, metadata)
                elif isinstance(event, tuple) and len(event) == 2:
                    chunk, _meta = event
                    if hasattr(chunk, 'content') and chunk.content:
                        yield {
                            "event": "token",
                            "data": json.dumps({"content": chunk.content}),
                        }

                await asyncio.sleep(0.001)

            # 最终状态
            final_state = await graph.aget_state(config)
            if final_state and final_state.values:
                state_dict = final_state.values
                messages = state_dict.get("messages", [])
                new_message = messages[-1]
                yield json.dumps({"event": "message", "data": new_message.model_dump()}, ensure_ascii=False)

        except asyncio.CancelledError:
            print(f"[Stream] Client disconnected for thread {thread_id}")
            yield {
                "event": "error",
                "data": json.dumps({"message": "Client disconnected"}),
            }
            raise

    return EventSourceResponse(event_generator())


# ===== 取消运行端点 =====
@app.post("/chat/cancel")
async def cancel_run(request: Request):
    """
    取消正在运行的图
    调用 LangGraph SDK 的 cancel 方法（action="interrupt"）
    """
    data = await request.json()
    thread_id = data.get("thread_id")
    run_id = data.get("run_id")  # 需要前端提供

    if not run_id:
        # 如果没有 run_id，尝试从 run_context 中获取
        run_id = run_context.get(thread_id, {}).get("run_id")

    if not run_id:
        return {"error": "No run found"}

    # 使用 SDK 客户端取消运行
    client = get_client(url="http://localhost:2024")  # 部署的 LangGraph 服务地址
    try:
        await client.runs.cancel(
            thread_id=thread_id,
            run_id=run_id,
            action="interrupt",  # 保留检查点，不删除
            wait=True  # 等待取消完成
        )
        return {"status": "cancelled", "thread_id": thread_id, "run_id": run_id}
    except Exception as e:
        return {"error": str(e)}


# ===== 恢复中断的运行 =====
@app.post("/chat/resume")
async def resume_run(request: Request):
    """
    恢复被中断的图
    通过 Command(resume=...) 提供用户输入
    """
    data = await request.json()
    thread_id = data.get("thread_id")
    resume_value = data.get("resume_value")  # 审批结果等

    config = {"configurable": {"thread_id": thread_id}}

    async def resume_generator():
        graph = get_graph()
        context = LeadContext(lead_graph=graph)
        try:
            async for event in graph.astream(
                    Command(resume=resume_value),
                    config,
                    context=context,
                    stream_mode="messages",
                    subgraphs=True,
                    version="v2"
            ):
                if isinstance(event, tuple) and len(event) >= 3:
                    _, stream_type, data = event
                    if stream_type == "messages":
                        if isinstance(data, tuple) and len(data) == 2:
                            msg, _meta = data
                        else:
                            msg = data
                        if hasattr(msg, 'content') and msg.content:
                            yield {
                                "event": "token",
                                "data": json.dumps({"content": msg.content}),
                            }
                elif isinstance(event, tuple) and len(event) == 2:
                    chunk, _meta = event
                    if hasattr(chunk, 'content') and chunk.content:
                        yield {
                            "event": "token",
                            "data": json.dumps({"content": chunk.content}),
                        }

            final_state = await graph.aget_state(config)
            if final_state and final_state.values:
                state_dict = final_state.values
                if hasattr(state_dict, 'model_dump'):
                    state_dict = state_dict.model_dump(mode='json')
                yield {
                    "event": "complete",
                    "data": json.dumps(state_dict),
                }

        except asyncio.CancelledError:
            yield {
                "event": "error",
                "data": json.dumps({"message": "Resume cancelled"}),
            }
            raise

    return EventSourceResponse(resume_generator())


# ===== 获取线程状态 =====
@app.get("/chat/state/{thread_id}")
async def get_state(thread_id: str):
    """
    获取指定线程的当前状态（包含中断时保存的 partial_output）
    """
    config = {"configurable": {"thread_id": thread_id}}
    state = await get_graph().aget_state(config)
    if not state:
        return {"thread_id": thread_id, "state": None}
    return {
        "thread_id": thread_id,
        "state": state.values,
        "next": state.next  # 如果有中断点，此字段不为空
    }


# ===== 挂载前端静态文件（必须在 API 路由之后注册） =====
app.mount("/", StaticFiles(directory=str(frontend_path), html=True), name="frontend")

# ===== 启动服务 =====
if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
