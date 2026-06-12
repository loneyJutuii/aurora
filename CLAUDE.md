# Aurora — AI 知识检索与对话平台

## 项目信息
- **开始时间**: 2026.6.4
- **架构**: Next.js (shadcn/ui) + FastAPI + Ollama
- **定位**: 学习 AI 前沿技术的前后端分离 RAG 项目

## 目录结构
- `backend/` — FastAPI 后端
- `frontend/` — Next.js 前端

## 技术栈
- 前端: Next.js 14 + Tailwind CSS + shadcn/ui
- 后端: FastAPI + LangChain + ChromaDB
- LLM: Ollama（qwen2.5:3b / llama3）
- Embedding: Ollama（bge-m3 / nomic-embed-text）

## 开发命令
- 后端: `cd backend && .venv\Scripts\activate && uvicorn main:app --reload --port 8000`
- 前端: `cd frontend && npm run dev`

## 当前状态
### 第一期 MVP（已完成）
- Phase 1-4 全部完成 ✅

### 第二期（2026.6.10-）
- 短期对话记忆 ✅
- 网页抓取 ✅
- 检索增强（混合检索 BM25 + 向量）✅
- 文档管理增强（删除、状态、切分预览）✅
- Agent（试用中 — qwen2.5:3b 对 tool calling 执行不稳定，后续优化）
- 部署（Nginx + 花生壳）✅

### 第三期（规划中，按顺序做）
1. 知识库按分类展示（卡片式布局）⏳
2. Prompt 编辑器 ⏳
3. 检索质量看板 ⏳
4. 模型管理与显存监控 ⏳
5. Agent + MCP（等 tool calling 稳定）

## API 接口
| 端点 | 说明 |
|------|------|
| GET /api/health | 健康检查 |
| POST /api/upload | 上传文档 |
| GET /api/documents | 文档列表 |
| POST /api/chat | SSE 流式聊天 |
| GET /api/stats | 统计信息 |
| POST /api/crawl | 网页抓取 |
| GET /api/stats | 统计信息（动态模型名） |

## 项目文档
规划文档放在 `FileAboutProject/` 下，按 MVP 阶段分目录

## 待解决问题
- ~~qwen2.5:3b tool calling 不稳定~~ → 已改为关键词路由方案
- `vector_store.py` 的 `OllamaEmbeddings` 内部 httpx 没设 `proxy=None`，代理可能干扰 embedding
- `_needs_search` 关键词列表太短，很多问法触发不了知识库检索
- 纯文本聊天正常，但上传文档后的知识检索在代理环境下可能报 502
- 花生壳域名外网访问成功，但移动端样式仍需打磨
- 模型文件路径未统一管理（仍用 Ollama 默认目录）
