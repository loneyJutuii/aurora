# Aurora 项目 — 第一期实施手册

> **日期**：2026.6.4
> **项目代号**：Aurora（曙光）
> **定位**：AI 知识检索与对话平台
> **架构**：Next.js (shadcn/ui) + FastAPI + Ollama

---

## 一、项目定位

**Aurora** 是一个 AI 知识检索与对话平台，通过构建一个完整的前后端分离 RAG 系统，学习 AI 领域前沿技术。

| 层级 | 技术 | 说明 |
|------|------|------|
| 前端 | Next.js 14 + Tailwind + shadcn/ui | 主流全栈框架，可视化能力强 |
| 后端 | FastAPI (Python 3.11) | Python AI 生态 |
| 向量库 | ChromaDB | 零配置嵌入式，适合 MVP |
| 文档元数据 | SQLite (SQLAlchemy) | 轻量，与 Chroma 互补 |
| LLM | Ollama（本地） | MVP 纯本地，后续扩展云端 |
| Embedding | bge-m3 (Ollama) | 中文语义理解强 |
| Agent / MCP | 第二期实现 | MVP 聚焦核心 RAG |

---

## 二、目录结构

```
D:\aurora\
│
├── backend\                      # FastAPI 后端
│   ├── app\
│   │   ├── api\                  # 路由层（控制器）
│   │   │   ├── chat.py           # /api/chat 对话接口
│   │   │   ├── documents.py      # /api/documents 文档管理
│   │   │   ├── models.py         # /api/models 模型管理
│   │   │   └── ingestion.py      # /api/ingestion 知识摄入
│   │   │
│   │   ├── core\                 # 领域模型 & 配置
│   │   │   ├── config.py
│   │   │   ├── schemas.py
│   │   │   └── dependencies.py
│   │   │
│   │   ├── ingestion\            # 知识摄入管线
│   │   │   ├── loader.py         # LoaderFactory
│   │   │   ├── chunker.py        # 切分器
│   │   │   └── embedder.py       # 向量化入库
│   │   │
│   │   ├── retrieval\            # 检索管线
│   │   │   ├── vector.py         # 向量检索
│   │   │   ├── hybrid.py         # 混合检索（预留）
│   │   │   └── reranker.py       # 重排序（预留）
│   │   │
│   │   ├── generation\           # 生成管线
│   │   │   ├── prompt.py         # Prompt 管理
│   │   │   └── llm.py            # LLM 调用 + SSE 流式
│   │   │
│   │   ├── models\               # 模型管理
│   │   │   ├── registry.py       # Model Registry
│   │   │   └── providers.py      # Provider 实现
│   │   │
│   │   ├── repository\           # DAO 层
│   │   │   ├── vector_store.py   # Chroma 封装
│   │   │   └── document_store.py # 文档元数据 SQLite
│   │   │
│   │   └── infra\                # 基础设施
│   │       └── logger.py
│   │
│   ├── uploads\                  # 上传文件存储
│   ├── data\                     # Chroma + SQLite 数据
│   ├── main.py                   # FastAPI 入口
│   ├── requirements.txt
│   └── .env
│
├── frontend\                     # Next.js 前端
│   ├── app\
│   │   ├── layout.tsx            # 全局布局
│   │   ├── page.tsx              # Dashboard (/)
│   │   ├── knowledge\            # 文档管理 (/knowledge)
│   │   ├── chat\                 # 对话 (/chat)
│   │   └── settings\             # 设置 (/settings)
│   ├── components\               # UI 组件
│   │   ├── chat\
│   │   ├── knowledge\
│   │   └── ui\
│   ├── lib\                      # API 封装
│   ├── tailwind.config.ts
│   ├── next.config.js
│   └── package.json
│
├── .gitignore
├── README.md
└── CLAUDE.md
```

---

## 三、Phase 1：项目骨架搭建

> 目标：后端能启动、前端能打开、前后端能通信

---

### Step 1 — 创建后端目录

在 D 盘根目录下操作：

```bash
mkdir D:\aurora
cd D:\aurora
```

然后依次创建后端子目录：

```bash
mkdir backend\app\api
mkdir backend\app\core
mkdir backend\app\ingestion
mkdir backend\app\retrieval
mkdir backend\app\generation
mkdir backend\app\models
mkdir backend\app\repository
mkdir backend\app\infra
mkdir backend\uploads
mkdir backend\data
```

**验证**：`dir backend\app` 能看到 8 个子文件夹

---

### Step 2 — 初始化 Python 环境

```bash
cd D:\aurora\backend
python -m venv .venv
```

激活虚拟环境：

```bash
.venv\Scripts\activate
```

命令行前面出现 `(.venv)` 即成功。

---

### Step 3 — 安装后端依赖

```bash
pip install fastapi uvicorn python-multipart pydantic python-dotenv
pip install langchain-core langchain-community langchain-chroma langchain-ollama langchain-text-splitters
pip install pypdf docx2txt chromadb
```

把安装的依赖写入文件：

```bash
pip freeze > requirements.txt
```

**学习点**：
- `fastapi` + `uvicorn`：高性能异步 Web 框架
- `langchain-*`：LangChain 生态的组件化 AI 开发库
- `pypdf` / `docx2txt`：不同文档格式的解析器
- `chromadb`：向量数据库

---

### Step 4 — 写 FastAPI 入口文件

新建 `backend\main.py`，写入：

```python
import os
import sys
from pathlib import Path

# 将项目根目录加入 Python 路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Aurora API")

# 允许前端 localhost:3000 跨域访问
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/api/health")
def health():
    return {"status": "ok", "project": "aurora"}
```

**学习点**：
- `CORSMiddleware`：前后端分离必须处理跨域
- `@app.get()`：FastAPI 的路由装饰器
- FastAPI 自动生成 Swagger 文档

---

### Step 5 — 启动后端测试

```bash
cd D:\aurora\backend
.venv\Scripts\activate
uvicorn main:app --reload --port 8000
```

**验证**：
- 浏览器打开 `http://localhost:8000/docs` — 能看到 Swagger 自动生成的 API 文档
- 浏览器打开 `http://localhost:8000/api/health` — 能看到 `{"status":"ok","project":"aurora"}`

---

### Step 6n — 创建前端项目

新开一个终端：

```bash
cd D:\aurora
npx create-next-app@latest frontend --typescript --tailwind --eslint
```

安装时选项：
- ✅ TypeScript
- ✅ Tailwind CSS
- ✅ ESLint
- 其余按默认即可

安装 shadcn/ui 组件库：

```bash
cd frontend
npx shadcn@latest init -d
```

添加要用到的 UI 组件：

```bash
npx shadcn@latest add button card input select toast
```

**学习点**：
- Next.js 14 App Router：基于文件系统的路由
- shadcn/ui：不是 npm 包，而是直接把组件源码拷到你项目里，完全可定制
- Tailwind CSS：原子化 CSS 框架

---

### Step 7 — 写前端全局布局

编辑 `frontend\app\layout.tsx`，加上侧边导航布局（参考代码略，你按 shadcn 的 Sidebar 组件写，或者先用简单的顶部导航）。

然后在 `frontend\app\page.tsx` 里写一个简单的首页卡片布局，标题为 "Aurora Dashboard"。

---

### Step 8 — 验证前后端通信

在 `frontend\app\page.tsx` 里加上一个"测试连接"按钮，点击时调用 `http://localhost:8000/api/health`：

```typescript
const res = await fetch("http://localhost:8000/api/health");
const data = await res.json();
console.log(data);
```

启动前端：

```bash
cd D:\aurora\frontend
npm run dev
```

浏览器打开 `http://localhost:3000`，点击按钮看控制台是否打印了 `{"status":"ok","project":"aurora"}`。

---

## 四、Phase 1 验证清单

完成后逐项检查：

- [ ] 后端 `uvicorn main:app --reload` 启动成功
- [ ] `http://localhost:8000/docs` 显示 Swagger 文档
- [ ] `http://localhost:8000/api/health` 返回 JSON
- [ ] 前端 `npm run dev` 启动成功
- [ ] `http://localhost:3000` 页面正常显示
- [ ] 前端调用后端 `/api/health` 成功拿到返回

**全部打勾 → Phase 1 完成，找我拿 Phase 2。**

---

## 五、学习要点总结

| 步骤 | 你学到了什么 |
|:-----|------------|
| Step 1-3 | 项目目录结构设计、Python 虚拟环境、依赖管理 |
| Step 4 | FastAPI 路由、CORS 跨域 |
| Step 5 | Swagger 自动文档、uvicorn 热重载 |
| Step 6 | Next.js 项目初始化、shadcn/ui 集成 |
| Step 7-8 | 前后端联调、fetch API |
