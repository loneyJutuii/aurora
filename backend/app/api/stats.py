from fastapi import APIRouter
from app.repository.vector_store import _get_vectorstore
from app.core.config import UPLOAD_DIR, LLM_MODEL

router = APIRouter(prefix="/api")


@router.get("/stats")
def get_stats():
    # 文档数 = uploads 目录的文件数
    doc_count = len([f for f in UPLOAD_DIR.iterdir() if f.is_file()])

    # 知识块数 = Chroma 里的文档数
    try:
        vs = _get_vectorstore()
        chunk_count = vs._collection.count()
    except:
        chunk_count = 0

    return {
        "documents": doc_count,
        "chunks": chunk_count,
        "model": LLM_MODEL,
    }