import os
import shutil
from pathlib import Path
from fastapi import APIRouter, UploadFile, File
from pydantic import BaseModel

from app.core.config import UPLOAD_DIR
from app.ingestion.loader import load_document
from app.ingestion.chunker import chunk_document
from app.repository.vector_store import add_documents
from app.repository.vector_store import delete_by_source

router = APIRouter(prefix="/api")


@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    file_path = UPLOAD_DIR / file.filename
    with open(file_path, "wb") as f:
        content = await file.read()
        f.write(content)

    docs = load_document(str(file_path))
    chunks = []
    for doc in docs:
        chunks.extend(chunk_document(doc, str(file_path)))
    add_documents(chunks)

    return {
        "message": "上传成功",
        "filename": file.filename,
        "chunks": len(chunks),
        "status": "已完成",
    }


@router.get("/documents")
def list_documents():
    files = []
    for f in UPLOAD_DIR.iterdir():
        if f.is_file():
            files.append(
                {"filename": f.name,
                 "size": f.stat().st_size,
                 "status": "已完成",
                 })
    return {"files": files}


@router.delete("/documents/{filename}")
def delete_document(filename: str):
    file_path = UPLOAD_DIR / filename
    delete_by_source(str(file_path))
    if file_path.exists():
        os.remove(file_path)
    return {"message": "删除成功", "filename": filename}


# 预览缓存（内存）
_preview_cache = {}

class ConfirmRequest(BaseModel):
    filename: str


@router.post("/preview")
async def preview_upload(file: UploadFile = File(...)):
    """上传文件，加载并切分，返回预览（不入库）"""
    content = await file.read()

    # 直接存到 uploads 目录
    file_path = UPLOAD_DIR / file.filename
    with open(file_path, "wb") as f:
        f.write(content)

    # 加载 + 切分
    docs = load_document(str(file_path))
    chunks = []
    for doc in docs:
        chunks.extend(chunk_document(doc, str(file_path)))

    # 预览文本（取前200字）
    chunk_texts = [c.page_content[:200] for c in chunks]

    # 缓存起来等确认
    _preview_cache[file.filename] = {
        "file_path": str(file_path),
        "chunks": chunks,
    }

    return {
        "filename": file.filename,
        "chunks": len(chunks),
        "preview": chunk_texts,
    }


@router.post("/confirm")
def confirm_upload(data: ConfirmRequest):
    """确认预览结果，真正存入向量库"""
    filename = data.filename

    if filename not in _preview_cache:
        return {"error": "未找到预览数据，请重新上传"}

    cache = _preview_cache[filename]
    chunks = cache["chunks"]

    # 向量化入库
    add_documents(chunks)

    # 清理缓存（文件已经在 uploads 里了，不用再移动）
    del _preview_cache[filename]

    return {
        "message": "入库成功",
        "filename": filename,
        "chunks": len(chunks),
    }