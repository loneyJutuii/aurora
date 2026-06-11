import json
from fastapi import APIRouter
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage

from app.core.config import LLM_MODEL, OLLAMA_BASE_URL
from app.retrieval.hybrid import hybrid_search

router = APIRouter(prefix="/api")

# 全局 LLM 实例
_llm = ChatOllama(model=LLM_MODEL, base_url=OLLAMA_BASE_URL, temperature=0)


class ChatRequest(BaseModel):
    question: str
    history: list = []


@router.post("/chat")
async def chat(body: ChatRequest):
    question = body.question

    # 1. 检索相关文档块
    docs = hybrid_search(question, k=5)

    # 2. 组装上下文
    if docs:
        context = "\n\n---\n\n".join([d.page_content for d in docs])
    else:
        context = ""

    # 3. 拼接历史对话
    history_text = ""
    for msg in body.history:
        role = "用户" if msg.get("role") == "user" else "AI"
        history_text += f"{role}：{msg.get('content', '')}\n"

    # 4. 组装 prompt
    if context:
        prompt = f"""你是一个基于用户个人知识库的技术助理。
请根据以下笔记内容和对话历史回答问题。如果内容不足以回答，请如实说不知道。
必须用中文回答。

对话历史：
{history_text}

笔记内容：
{context}

问题：{question}"""
    else:
        prompt = f"请用中文回答：{question}"

    # 5. SSE 流式返回
    async def event_stream():
        full = ""
        messages = [HumanMessage(content=prompt)]
        async for chunk in _llm.astream(messages):
            content = chunk.content
            if content:
                full += content
                yield f"data: {json.dumps({'token': content}, ensure_ascii=False)}\n\n"
        yield f"data: {json.dumps({'done': True, 'full': full}, ensure_ascii=False)}\n\n"

    return StreamingResponse(event_stream(), media_type="text/event-stream")