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
- 模型: Ollama（llama3 / bge-m3）

## 开发命令
- 后端: `cd backend && .venv\Scripts\activate && uvicorn main:app --reload --port 8000`
- 前端: `cd frontend && npm run dev`

## 当前状态
### 已完成 (2026.6.7)
- Phase 1: 项目骨架搭建 ✅
- Phase 2: 文档摄入管线 ✅
  - Loader: PDF/DOCX/MD/TXT
  - Chunker: 层级感知 + 通用递归切分
  - Vector Store: Chroma 封装
- Phase 3: 检索 + 生成管线 ✅
  - Model Registry (Ollama)
  - SSE 流式聊天接口
- Phase 4: 前端页面 ✅
  - Dashboard (统计卡片 + 测试连接)
  - Chat (流式对话)
  - Knowledge (上传 + 文档列表)
  - Settings (配置展示)

### 第二期进行中 (2026.6.10-)
- 短期对话记忆 ✅
- 网页抓取 ✅
- 检索增强 ⏳

## API 接口
| 端点 | 说明 |
|------|------|
| GET /api/health | 健康检查 |
| POST /api/upload | 上传文档 |
| GET /api/documents | 文档列表 |
| POST /api/chat | SSE 流式聊天 |
| GET /api/stats | 统计信息 |
| POST /api/crawl | 网页抓取 |

## 项目文档
规划文档放在 `FileAboutProject/` 下，按 MVP 阶段分目录
