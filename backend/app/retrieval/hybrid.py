"""
混合检索器：向量检索 + BM25 检索，结果合并去重
"""
from langchain_core.documents import Document

from app.repository.vector_store import _get_vectorstore
from app.retrieval.bm25 import BM25

# 全局 BM25 实例（需要先初始化）
_bm25 = BM25()
_initialized = False


def _ensure_bm25_ready():
    """确保 BM25 索引已建立"""
    global _initialized
    if not _initialized:
        vs = _get_vectorstore()
        all_docs = vs.get()
        if all_docs and all_docs.get("documents"):
            documents = [
                Document(page_content=t) for t in all_docs["documents"]
            ]
            _bm25.fit(documents)
        _initialized = True


def hybrid_search(query: str, k: int = 3) -> list[Document]:
    """
    混合检索：向量检索 + BM25 检索，合并去重后返回 top-k

    参数:
        query: 用户问题
        k: 返回结果数
    返回:
        Document 列表
    """
    _ensure_bm25_ready()

    # 1. 向量检索（取 top-k*2 保证合并后有足够结果）
    vs = _get_vectorstore()
    vector_results = vs.similarity_search(query, k=k * 2)

    # 2. BM25 检索
    bm25_results = _bm25.search(query, k=k * 2)

    # 3. 合并去重（向量结果优先，BM25 补充）
    seen_contents = set()
    merged = []

    for doc in vector_results + bm25_results:
        if doc.page_content not in seen_contents:
            seen_contents.add(doc.page_content)
            merged.append(doc)

    return merged[:k]
