"""通过LangGraph多智能体工作流处理请求。"""

from fastapi import APIRouter, Depends, HTTPException
from langchain_core.messages import HumanMessage
from api.deps import get_graph, require_teacher
from models.schemas import ChatRequest, ChatResponse
from data.mysql_store import connection
import aiomysql
import json
import uuid

router = APIRouter(prefix="/api/chat", tags=["多智能体对话"])


@router.post("", response_model=ChatResponse)
async def chat(
    request: ChatRequest,
    user: dict = Depends(require_teacher),
    graph=Depends(get_graph),
):
    result = await graph.ainvoke({"messages": [HumanMessage(content=request.message)]})
    content = str(result["messages"][-1].content)
    intent = result.get("intent", "chitchat")
    return ChatResponse(content=content, intent=intent)


from langchain_core.messages import AIMessageChunk
from starlette.responses import StreamingResponse


@router.post("/stream")
async def chat_stream(
    request: ChatRequest,
    user: dict = Depends(require_teacher),
    graph=Depends(get_graph),
):
    # 如果提供了 thread_id，尝试更新会话的 updated_at
    thread_id = getattr(request, "thread_id", None)

    async def event_generator():
        nonlocal thread_id
        try:
            async for msg, metadata in graph.astream(
                {"messages": [HumanMessage(content=request.message)]},
                stream_mode="messages",
            ):
                # 只流式输出非supervisor节点的AI消息片段
                node = metadata.get("langgraph_node", "")
                if node == "supervisor":
                    continue
                # data:{type:token,content:具体的内容}
                if isinstance(msg, AIMessageChunk) and msg.content:
                    yield f"data: {json.dumps({'type': 'token', 'content': msg.content}, ensure_ascii=False)}\n\n"

            # 如果没有 thread_id，说明是新会话，生成一个
            if not thread_id:
                thread_id = str(uuid.uuid4())
                # 保存新会话到数据库
                await _save_conversation(thread_id, request.message, user["user_id"])

            # 更新会话的 updated_at
            await _touch_conversation(thread_id)

            yield f"data: {json.dumps({'type': 'done', 'thread_id': thread_id}, ensure_ascii=False)}\n\n"
        except Exception as e:
            yield f"data: {json.dumps({'type': 'error', 'message': str(e)}, ensure_ascii=False)}\n\n"

    return StreamingResponse(
        event_generator(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "X-Accel-Buffering": "no",
            "Connection": "keep-alive",
        },
    )


# ========== 会话管理接口 ==========


@router.get("/conversations")
async def list_conversations(user: dict = Depends(require_teacher)):
    """列出当前用户的所有会话"""
    async with connection() as conn:
        async with conn.cursor(aiomysql.DictCursor) as cursor:
            await cursor.execute(
                "SELECT thread_id, title, created_at, updated_at "
                "FROM conversations WHERE user_id=%s ORDER BY updated_at DESC",
                (user["user_id"],),
            )
            items = await cursor.fetchall()
            # 将日期转为字符串
            for item in items:
                for key in ("created_at", "updated_at"):
                    if item[key] is not None:
                        item[key] = str(item[key])
            return {"items": items}


@router.get("/conversations/{thread_id}/messages")
async def get_messages(thread_id: str, user: dict = Depends(require_teacher)):
    """查询指定会话的消息历史"""
    async with connection() as conn:
        async with conn.cursor(aiomysql.DictCursor) as cursor:
            # 验证会话属于当前用户
            await cursor.execute(
                "SELECT thread_id FROM conversations WHERE thread_id=%s AND user_id=%s",
                (thread_id, user["user_id"]),
            )
            conv = await cursor.fetchone()
            if not conv:
                raise HTTPException(404, "会话不存在")

            # 获取该会话的消息
            await cursor.execute(
                "SELECT role, content FROM messages WHERE conversation_id=%s ORDER BY created_at",
                (thread_id,),
            )
            messages = await cursor.fetchall()
            return {"messages": messages}


@router.delete("/conversations/{thread_id}")
async def delete_conversation(thread_id: str, user: dict = Depends(require_teacher)):
    """删除指定会话及其消息"""
    async with connection() as conn:
        async with conn.cursor() as cursor:
            # 验证会话属于当前用户
            await cursor.execute(
                "SELECT thread_id FROM conversations WHERE thread_id=%s AND user_id=%s",
                (thread_id, user["user_id"]),
            )
            conv = await cursor.fetchone()
            if not conv:
                raise HTTPException(404, "会话不存在")

            # 删除消息
            await cursor.execute("DELETE FROM messages WHERE conversation_id=%s", (thread_id,))
            # 删除会话
            await cursor.execute("DELETE FROM conversations WHERE thread_id=%s", (thread_id,))
        await conn.commit()
    return {"ok": True}


# ========== 内部辅助函数 ==========


async def _save_conversation(thread_id: str, first_message: str, user_id: str):
    """保存新会话到数据库"""
    title = first_message[:20].strip() + ("..." if len(first_message) > 20 else "")
    from datetime import datetime, timezone
    now = datetime.now(timezone.utc).isoformat(timespec="seconds")

    async with connection() as conn:
        async with conn.cursor() as cursor:
            await cursor.execute(
                "INSERT INTO conversations (thread_id, title, user_id, created_at, updated_at) "
                "VALUES (%s, %s, %s, %s, %s)",
                (thread_id, title, user_id, now, now),
            )
        await conn.commit()


async def _touch_conversation(thread_id: str):
    """更新会话的 updated_at 时间戳"""
    from datetime import datetime, timezone
    now = datetime.now(timezone.utc).isoformat(timespec="seconds")

    async with connection() as conn:
        async with conn.cursor() as cursor:
            await cursor.execute(
                "UPDATE conversations SET updated_at=%s WHERE thread_id=%s",
                (now, thread_id),
            )
        await conn.commit()
