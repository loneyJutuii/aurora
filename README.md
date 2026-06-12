# Aurora — AI 知识检索与对话平台

![version](https://img.shields.io/badge/version-1.0.0-blue)
![license](https://img.shields.io/badge/license-MIT-green)

Aurora 是一个前后端分离的 RAG（检索增强生成）系统，帮助你上传文档、建立知识库，并通过 AI 对话的方式从知识库中获取答案。

## 技术栈

| 层级 | 技术 |
|------|------|
| 前端 | Next.js 14 + Tailwind CSS + shadcn/ui |
| 后端 | FastAPI (Python 3.11) |
| 向量库 | ChromaDB |
| LLM | Ollama（qwen2.5:3b / llama3） |
| Embedding | Ollama（bge-m3 / nomic-embed-text） |

## 项目结构

```
D:\aurora\
├── backend\                    # FastAPI 后端
│   ├── app\
│   │   ├── api\              # API 路由层
│   │   ├── core\             # 配置与数据模型
│   │   ├── ingestion\        # 文档摄入管线
│   │   ├── retrieval\        # 检索管线
│   │   ├── generation\       # LLM 生成管线
│   │   ├── models\           # 模型注册表
│   │   ├── repository\       # 数据持久层
│   │   └── infra\            # 基础设施
│   ├── data\                 # Chroma 数据存储
│   ├── uploads\              # 上传文件
│   └── main.py               # 服务入口
│
├── frontend\                   # Next.js 前端
│   └── app\
│       ├── page.tsx          # Dashboard
│       ├── chat\             # 对话页面
│       ├── knowledge\        # 知识库管理
│       └── settings\         # 设置
│
├── FileAboutProject\           # 项目规划文档
├── start.bat                   # 一键启动
└── stop.bat                    # 一键关闭
```

## 快速开始

### 前置条件

- Python 3.11+
- Node.js 18+
- [Ollama](https://ollama.com/)（本地模型引擎）

### 安装

```bash
# 1. 启动 Ollama 并下载模型
ollama pull llama3
ollama pull bge-m3

# 2. 安装后端依赖
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt

# 3. 安装前端依赖
cd ../frontend
npm install
```

### 启动

双击 `start.bat`，或手动分终端启动：

```bash
# 终端 1：Ollama
ollama serve

# 终端 2：后端
cd backend
.venv\Scripts\activate
set CUDA_VISIBLE_DEVICES=
set NO_PROXY=localhost,127.0.0.1
uvicorn main:app --reload --port 8000

# 终端 3：前端
cd frontend
npm run dev

# 终端 4：Nginx（可选，合并端口用）
cd D:\nginx-1.31.1
nginx.exe
```

访问：
- `http://localhost:3000`（前端直连）
- `http://localhost:8888`（通过 Nginx，前后端同源）

## 功能列表

- [x] 多格式文档上传（PDF / DOCX / MD / TXT）
- [x] 网页内容抓取入库
- [x] 智能切分（Markdown 层级感知 + 通用递归切分）
- [x] 语义检索 + BM25 混合检索
- [x] SSE 流式对话
- [x] 多轮对话记忆
- [x] Dashboard 实时统计
- [x] 文档删除管理
- [x] 关键词路由检索（代替 Agent，稳定可靠）
- [x] 外部网络部署（Nginx + 花生壳）✅
- [ ] 模型管理与显存监控
- [ ] 知识库按分类展示
- [ ] Agent + MCP

## API 接口

| 端点 | 方法 | 说明 |
|------|------|------|
| /api/health | GET | 健康检查 |
| /api/stats | GET | 系统统计 |
| /api/upload | POST | 上传文档 |
| /api/documents | GET | 文档列表 |
| /api/documents/{filename} | DELETE | 删除文档 |
| /api/preview | POST | 切分预览 |
| /api/confirm | POST | 确认入库 |
| /api/crawl | POST | 网页抓取 |
| /api/chat | POST | SSE 流式聊天 |

## 项目规划

各阶段规划文档见 `FileAboutProject/` 目录。

## 许可证

MIT
