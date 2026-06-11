# Aurora Phase 2：文档摄入管线

> **日期**：2026.6.7
> **目标**：用户上传文档 → 加载解析 → 切分 → 向量化 → 存入 Chroma
> **今天要写的文件**：5 个

---

## 一、什么是文档摄入管线

```
用户上传文件 (PDF/DOCX/MD/TXT)
    ↓
Loader: 读取文件，提取文字内容
    ↓
Chunker: 把长文本切成小块（chunk）
    ↓
Embedder: 每块转成向量 → 存入 Chroma 向量库
```

这是 RAG 系统的入口。没有这步，知识就进不了数据库，后续检索和问答都做不了。

---

## 二、今天要写的 5 个文件

按顺序写，每写完一个告诉我，我讲原理 → 发代码 → 你敲进去。

| 序号 | 文件 | 作用 | 难度 |
|------|------|------|------|
| 1 | `backend/app/core/__init__.py` | 让 Python 把 `core` 当包导入 | 简单 |
| 2 | `backend/app/core/config.py` | 全局配置（路径、模型名） | 简单 |
| 3 | `backend/app/repository/__init__.py` | 同上，让 `repository` 成为包 | 简单 |
| 4 | `backend/app/repository/vector_store.py` | Chroma 向量库封装（增删查） | 中等 |
| 5 | `backend/app/ingestion/__init__.py` | 让 `ingestion` 成为包 | 简单 |
| 6 | `backend/app/ingestion/loader.py` | LoaderFactory：读取 PDF/DOCX/MD/TXT | 中等 |
| 7 | `backend/app/ingestion/chunker.py` | 切分器：把长文本切成知识块 | 中等 |

说明：
- `__init__.py` 是空文件，作用是让 Python 把目录当包来导入
- 先写 config.py 是因为其他文件要引用它的配置
- 先写 vector_store.py 是因为后续摄入和检索都要用它
- loader.py 和 chunker.py 是摄入管线的核心

---

## 三、学到的东西

| 文件 | 学习点 |
|------|--------|
| `config.py` | 配置管理、路径拼接、环境变量 |
| `vector_store.py` | 向量数据库的概念、CRUD 封装 |
| `loader.py` | 策略模式（根据文件类型选不同解析器） |
| `chunker.py` | 切分策略对比：固定大小 vs 语义感知 vs 层级感知 |
