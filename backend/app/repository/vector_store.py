import os
from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings
from langchain_core.documents import Document

# 强制 httpx 不走代理连接本地
os.environ.setdefault("NO_PROXY", "localhost,127.0.0.1,::1")

from app.core.config import (
    EMBEDDING_MODEL,
    OLLAMA_BASE_URL,
    CHROMA_COLLECTION_NAME,
    CHROMA_PERSIST_DIR,
)


# 全局唯一的 Embedding 实例
_embeddings = OllamaEmbeddings(model=EMBEDDING_MODEL, base_url=OLLAMA_BASE_URL)


def _get_vectorstore() -> Chroma:
    """获取或创建 Chroma 向量库实例"""
    return Chroma(
        collection_name=CHROMA_COLLECTION_NAME,
        embedding_function=_embeddings,
        persist_directory=CHROMA_PERSIST_DIR,
    )


def add_documents(docs: list[Document]) -> None:
    """将文档块向量化后存入 Chroma"""
    vectorstore = _get_vectorstore()
    vectorstore.add_documents(docs)

def delete_by_source(source: str) -> None:
    """根据来源路径删除对应的文档块"""
    vectorstore = _get_vectorstore()
    # 先按 metadata 中的 source 过滤出文档 id
    results = vectorstore.get(where={"source": source})
    ids = results.get("ids", [])
    if ids:
        vectorstore.delete(ids=ids)

def similarity_search(query: str, k: int = 3) -> list[Document]:
    """检索与 query 最相似的 k 个文档块"""
    vectorstore = _get_vectorstore()
    return vectorstore.similarity_search(query, k=k)


def delete_collection() -> None:
    """清空整个集合"""
    vectorstore = _get_vectorstore()
    vectorstore.delete_collection()