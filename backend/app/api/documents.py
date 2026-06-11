import os
import shutil
from pathlib import Path
from fastapi import APIRouter, UploadFile, File

from app.core.config import UPLOAD_DIR
from app.ingestion.loader import load_document
from app.ingestion.chunker import chunk_document
from app.repository.vector_store import add_documents

router = APIRouter(prefix="/api")


@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    # 1. 保存上传的文件到 uploads/ 目录
    file_path = UPLOAD_DIR / file.filename
    with open(file_path, "wb") as f:
        content = await file.read()
        f.write(content)

    # 2. 走摄入管线：加载 → 切分 → 入库
    docs = load_document(str(file_path))

    chunks = []
    for doc in docs:
        chunks.extend(chunk_document(doc, str(file_path)))

    add_documents(chunks)

    return {
        "message": "上传成功",
        "filename": file.filename,
        "chunks": len(chunks),
    }


@router.get("/documents")
def list_documents():
    files = []
    for f in UPLOAD_DIR.iterdir():
        if f.is_file():
            files.append({"filename": f.name, "size": f.stat().st_size})
    return {"files": files}