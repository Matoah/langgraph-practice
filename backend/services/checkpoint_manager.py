"""
LangGraph PostgresSaver 管理模块

提供 AsyncPostgresSaver 单例、表初始化、以及 checkpoint → 前端消息格式的转换。
使用 AsyncPostgresSaver 以支持 graph.astream() 等异步方法。
"""
import logging

import psycopg
from langgraph.checkpoint.postgres.aio import AsyncPostgresSaver

logger = logging.getLogger(__name__)

_checkpointer: AsyncPostgresSaver | None = None
_conn: psycopg.AsyncConnection | None = None


def _build_conn_string() -> str:
    """从 DatabaseConfig 构建 psycopg3 连接字符串"""
    return (
        f"postgresql://postgres:"
        f"@localhost:5432/langgraph-practice"
    )


async def init_checkpointer() -> None:
    """在 uvicorn 事件循环内初始化 AsyncPostgresSaver（服务启动时调用一次）"""
    global _checkpointer, _conn
    conn_string = _build_conn_string()
    _conn = await psycopg.AsyncConnection.connect(
        conn_string, autocommit=True, prepare_threshold=0
    )
    _checkpointer = AsyncPostgresSaver(_conn)
    await _checkpointer.setup()
    logger.info("AsyncPostgresSaver 已初始化（checkpoints / checkpoint_blobs / checkpoint_writes 表就绪）")


def get_checkpointer() -> AsyncPostgresSaver:
    """获取已初始化的 AsyncPostgresSaver 单例"""
    if _checkpointer is None:
        raise RuntimeError("Checkpointer 尚未初始化，请先调用 init_checkpointer()")
    return _checkpointer


async def close_checkpointer() -> None:
    """关闭 AsyncPostgresSaver 连接（在 lifespan shutdown 中调用）"""
    global _checkpointer, _conn
    if _conn is not None:
        await _conn.close()
        _conn = None
        _checkpointer = None
        logger.info("AsyncPostgresSaver 已关闭")


def delete_messages(task_id: str) -> None:
    """根据任务 ID 删除历史聊天记录（checkpoints + blobs + writes）"""
    checkpointer = get_checkpointer()
    checkpointer.delete_thread(task_id)
    logger.info("已删除任务 %s 的聊天记录", task_id)


def get_messages(task_id: str) -> list[dict]:
    """
    从 PostgresSaver checkpoint 中提取任务对话消息

    读取最新 checkpoint 的 messages 字段，转换为前端 Message 格式。
    消息由 graph 节点在执行过程中追加到 state.messages 列表。
    对有附件的任务，在消息列表末尾注入一条进度消息，使历史记录中保留 ProgressCard。
    """
    checkpointer = get_checkpointer()
    config = {"configurable": {"thread_id": task_id}}
    checkpoint_tuple = checkpointer.get_tuple(config)

    if checkpoint_tuple is None:
        return []

    state = checkpoint_tuple.checkpoint.get("channel_values", {})
    raw_messages: list[dict] = state.get("messages", [])

    result: list[dict] = []

    for msg in raw_messages:
        item: dict = {
            "id": msg.get("id", ""),
            "task_id": task_id,
            "query": msg.get("query", ""),
            "answer": msg.get("answer"),
            "error": msg.get("error"),
            "created_at": msg.get("created_at", ""),
            "files": msg.get("files", []),
            "type": msg.get("type", ""),
            "section_id": msg.get("chapterId", ""),
            "retriever_resources": [{
                "id": resource.get("metadata", {}).get("segment_id", ""),
                "document_name": resource.get("metadata", {}).get("document_name", ""),
                "document_id": resource.get("metadata", {}).get("document_id", ""),
            } for resource in msg.get("retriever_resources", [])],
        }
        if msg.get("type") == "clarification":
            item["question"] = msg.get("question", "")
            item["clarification_type"] = msg.get("clarification_type", "")
            item["context"] = msg.get("context")
            item["options"] = msg.get("options")

        result.append(item)

    # 对有附件的任务注入进度消息，确保历史记录中显示 ProgressCard
    # 进度消息插入在最后一条用户消息之后、AI 回复之前，与实时展示顺序一致
    try:
        from services.task import get_task_status_info
        status_info = get_task_status_info(task_id)
        stages = status_info.get("stages", {})
        upload_files = stages.get("upload", {}).get("files", [])
        if upload_files:
            from utils import new_uuid
            from datetime import datetime, timezone
            progress_msg = {
                "id": new_uuid(),
                "task_id": task_id,
                "query": "",
                "answer": None,
                "error": None,
                "created_at": datetime.now(timezone.utc).isoformat(),
                "files": [],
                "type": "progress",
                "section_id": "",
                "retriever_resources": [],
                "progress_stages": stages,
                "progress_cancellable": False,
            }
            # 找到第一条用户消息（文件上传消息）的位置，插入其后
            insert_idx = len(result)
            for i in range(len(result)):
                if result[i].get("type") == "user":
                    insert_idx = i + 1
                    break
            result.insert(insert_idx, progress_msg)
    except Exception:
        logger.exception("注入进度消息失败: task_id=%s", task_id)

    return result


def update_checkpoint_message(task_id: str, section_id: str, new_content: str) -> bool:
    """
    更新 checkpoint 中对应章节的消息内容

    通过 section_id（对应消息的 chapterId 字段）定位 checkpoint 中的消息，
    更新其 answer 字段，并通过 graph.update_state 写入新的 checkpoint。

    :param task_id: 任务ID（thread_id）
    :param section_id: 章节ID
    :param new_content: 新的 Markdown 内容
    :return: 是否成功更新
    """
    import copy
    from graphs.lead_graph.index import get_graph

    checkpointer = get_checkpointer()
    config = {"configurable": {"thread_id": task_id}}
    checkpoint_tuple = checkpointer.get_tuple(config)

    if checkpoint_tuple is None:
        logger.warning("未找到任务 %s 的 checkpoint，跳过消息更新", task_id)
        return False

    messages: list[dict] = copy.deepcopy(
        checkpoint_tuple.checkpoint.get("channel_values", {}).get("messages", [])
    )

    updated = False
    for msg in messages:
        if msg.get("chapterId") == section_id:
            msg["answer"] = new_content
            updated = True
            break

    if not updated:
        logger.warning("checkpoint 中未找到 section_id=%s 的消息，跳过更新", section_id)
        return False

    get_graph().update_state(config, {"messages": messages})
    logger.info("已通过 update_state 更新 checkpoint 中 section_id=%s 的消息内容", section_id)
    return True


def delete_checkpoint_messages_by_sections(task_id: str, section_ids: set[str]) -> bool:
    """
    从 checkpoint 中删除指定 section_id 的消息

    :param task_id: 任务ID（thread_id）
    :param section_ids: 要删除的章节 ID 集合
    :return: 是否成功
    """
    import copy
    from graphs.lead_graph.index import get_graph

    checkpointer = get_checkpointer()
    config = {"configurable": {"thread_id": task_id}}
    checkpoint_tuple = checkpointer.get_tuple(config)

    if checkpoint_tuple is None:
        return False

    messages: list[dict] = copy.deepcopy(
        checkpoint_tuple.checkpoint.get("channel_values", {}).get("messages", [])
    )

    original_count = len(messages)
    filtered = [msg for msg in messages if msg.get("chapterId") not in section_ids]

    if len(filtered) == original_count:
        return False

    get_graph().update_state(config, {"messages": filtered})
    logger.info("已从 checkpoint 中删除 %d 条章节消息（section_ids=%s）", original_count - len(filtered), section_ids)
    return True


def delete_checkpoint_message_by_id(task_id: str, message_id: str) -> bool:
    """
    从 checkpoint 中删除指定 message_id 的单条消息
    如果消息关联了章节（chapterId），同步清空对应章节内容和状态

    :param task_id: 任务ID（thread_id）
    :param message_id: 消息 ID
    :return: 是否成功删除
    """
    import copy
    from graphs.lead_graph.index import get_graph

    checkpointer = get_checkpointer()
    config = {"configurable": {"thread_id": task_id}}
    checkpoint_tuple = checkpointer.get_tuple(config)

    if checkpoint_tuple is None:
        logger.warning("未找到任务 %s 的 checkpoint，跳过消息删除", task_id)
        return False

    messages: list[dict] = copy.deepcopy(
        checkpoint_tuple.checkpoint.get("channel_values", {}).get("messages", [])
    )

    # 找到被删除的消息，提取其 chapterId
    deleted_msg = None
    for msg in messages:
        if msg.get("id") == message_id:
            deleted_msg = msg
            break

    original_count = len(messages)
    filtered = [msg for msg in messages if msg.get("id") != message_id]

    if len(filtered) == original_count:
        logger.warning("checkpoint 中未找到 message_id=%s 的消息，跳过删除", message_id)
        return False

    get_graph().update_state(config, {"messages": filtered})
    logger.info("已从 checkpoint 中删除消息 message_id=%s", message_id)

    # 如果被删除的消息关联了章节，清空该章节内容和状态
    if deleted_msg:
        section_id = deleted_msg.get("chapterId")
        if section_id:
            try:
                from services.task_section import clear_section_content
                if clear_section_content(section_id):
                    logger.info("已清空章节 %s 的内容，状态重置为 pending", section_id)
            except Exception:
                logger.exception("清空章节内容失败: section_id=%s", section_id)

    return True
