from fastapi import APIRouter
from pydantic import BaseModel

from app.ingestion.web_loader import load_webpage
from app.ingestion.chunker import chunk_document
from app.repository.vector_store import add_documents

router = APIRouter(prefix="/api")


class CrawlRequest(BaseModel):
    url: str


@router.post("/crawl")
def crawl(body: CrawlRequest):
    docs = load_webpage(body.url)

    chunks = []
    for doc in docs:
        chunks.extend(chunk_document(doc, body.url))

    add_documents(chunks)

    return {"message": "抓取成功", "url": body.url, "chunks": len(chunks)}