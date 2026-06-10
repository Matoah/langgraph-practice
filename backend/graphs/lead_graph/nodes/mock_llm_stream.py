from langchain_core.messages import AIMessageChunk

async def mock_llm_stream(content: str, node_name: str = "unknown"):
    """
    模拟 LLM 的流式输出
    实际使用时替换为：async for chunk in llm.astream(messages)
    """
    for i in range(0, len(content), 5):  # 每次输出 5 个字符
        chunk_text = content[i:i + 5]
        # 构造符合 `messages` 流模式的 AIMessageChunk
        msg = AIMessageChunk(content=chunk_text)
        yield (msg, {"langgraph_node": node_name, "step": i // 5})
        import asyncio
        await asyncio.sleep(0.1)  # 模拟真实 LLM 的逐 token 输出