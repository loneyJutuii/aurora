# Aurora Phase 3：检索 + 生成管线

> **日期**：2026.6.7
> **目标**：用户提问 → 检索知识库 → LLM 生成回答 → 流式返回前端
> **今天要写的文件**：5 个

---

## 一、架构概览

前端上传文件、提问，流程如下：

```
前端 POST /api/upload (上传文件)
    ↓
后端接收 → 存入 uploads/ 目录
    ↓
调用 ingestion/loader → chunker → vector_store
    ↓
返回成功
```

```
前端 POST /api/chat (用户提问)
    ↓
后端接收问题
    ↓
retrieval/vector.py: 去 Chroma 检索相关块
    ↓
generation/llm.py: 把上下文 + 问题拼成 prompt
    ↓
调 Ollama 生成回答（SSE 流式）
    ↓
前端逐 token 显示
```

---

## 二、今天要写/改的 5 个文件

| 序号 | 文件 | 作用 |
|------|------|------|
| 1 | `backend/app/api/__init__.py` | 空文件 |
| 2 | `backend/app/api/documents.py` | 上传文档的 API 路由 |
| 3 | `backend/app/generation/__init__.py` | 空文件 |
| 4 | `backend/app/generation/llm.py` | LLM 调用（检索 + 生成 + 流式） |
| 5 | `backend/main.py`（修改） | 注册路由、注册静态文件目录 |

---

## 三、涉及的新概念

| 概念 | 说明 |
|------|------|
| `APIRouter` | FastAPI 的路由分组，不同模块的路由写在不同文件里 |
| `UploadFile` | FastAPI 的文件上传类型，自动处理 multipart |
| SSE | Server-Sent Events，服务器向客户端逐条推送数据 |
| `async / await` | Python 异步编程，不阻塞等待 IO |

---

## 四、验证方式

用 Swagger 文档测试：

1. 启动后端
2. 浏览器打开 `http://localhost:8000/docs`
3. 找到 `/api/upload` → 上传一个 .md 文件
4. 找到 `/api/chat` → 输入一个问题 → 看流式返回
