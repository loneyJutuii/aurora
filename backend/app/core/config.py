import os
from pathlib import Path


# 项目根目录：backend/ 的上一级，即 aurora/
BASE_DIR = Path(__file__).resolve().parent.parent.parent

# 数据存储目录
DATA_DIR = BASE_DIR / "data"           # Chroma 和 SQLite 放这里
UPLOAD_DIR = BASE_DIR / "uploads"      # 上传的原始文件放这里

# 确保目录存在
DATA_DIR.mkdir(parents=True, exist_ok=True)
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

# 模型配置
EMBEDDING_MODEL = "bge-m3"             # 向量化模型
LLM_MODEL = "qwen2.5:3b"                    # 对话模型
OLLAMA_BASE_URL = "http://localhost:11434"  # Ollama 服务地址

# Chroma 配置
CHROMA_COLLECTION_NAME = "aurora_docs"  # 集合名
CHROMA_PERSIST_DIR = str(DATA_DIR)      # 持久化路径