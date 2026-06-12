import json
from fastapi import APIRouter
from fastapi.responses import StreamingResponse
from pydantic import BaseModel

from app.core.config import OLLAMA_BASE_URL
from app.retrieval.hybrid import hybrid_search
import httpx

router = APIRouter(prefix="/api")

LLM_MODEL = "qwen2.5:3b"


def _needs_search(question: str) -> bool:
    keywords = [
        "环境", "安装", "依赖", "检索", "进度", "日志",
        "做了什么", "学了什么", "踩坑", "部署", "配置", "代码",
        "怎么", "什么", "为啥", "为什么", "原因", "说说", "讲一下",
        "第一天", "之后", "之前", "后来", "最近", "目前",
        "5.23", "5.24", "5.25", "5.29", "6.4", "6.7", "6.10",
    ]
    return any(kw in question for kw in keywords)


class ChatRequest(BaseModel):
    question: str
    history: list = []


@router.post("/chat")
async def chat(body: ChatRequest):
    question = body.question

    # 拼历史对话
    history_text = ""
    for msg in body.history:
        role = "用户" if msg.get("role") == "user" else "AI"
        history_text += f"{role}：{msg.get('content', '')}\n"

    # 检索知识库
    context = ""
    if _needs_search(question):
        docs = hybrid_search(question, k=3)
        if docs:
            context = "\n\n---\n\n".join([d.page_content for d in docs])

    # 拼 prompt
    if context:
        prompt = f"你是一个技术助理。根据以下信息回答。必须用中文。\n\n对话历史：\n{history_text}\n\n笔记：\n{context}\n\n问题：{question}"
    else:
        prompt = f"你是一个技术助理。用中文回答。\n\n对话历史：\n{history_text}\n\n问题：{question}"

    async def event_stream():
        full = ""
        async with httpx.AsyncClient(proxy=None) as client:
            async with client.stream(
                "POST", f"{OLLAMA_BASE_URL}/api/chat",
                json={"model": LLM_MODEL, "messages": [{"role": "user", "content": prompt}], "stream": True},
                timeout=120,
            ) as resp:
                async for line in resp.aiter_lines():
                    if line:
                        try:
                            data = json.loads(line)
                            content = data.get("message", {}).get("content", "")
                            if content:
                                full += content
                                yield f"data: {json.dumps({'token': content}, ensure_ascii=False)}\n\n"
                            if data.get("done"):
                                yield f"data: {json.dumps({'done': True, 'full': full}, ensure_ascii=False)}\n\n"
                        except json.JSONDecodeError:
                            pass

    return StreamingResponse(event_stream(), media_type="text/event-stream")
