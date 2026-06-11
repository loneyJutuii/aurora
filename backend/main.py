import os
import sys

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles


from app.core.config import UPLOAD_DIR
from app.api.documents import router as documents_router#导入切分文档的api
from app.generation.llm import router as chat_router#导入连接后端llm的api
from app.api.stats import router as stats_router #导入在控制面板更新状态的api
from app.api.crawl import router as crawl_router #导入爬取网页的api

app = FastAPI(title="Aurora API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册路由模块
app.include_router(documents_router)
app.include_router(chat_router)
app.include_router(stats_router)
app.include_router(crawl_router)

@app.get("/api/health")
def health():
    return {"status": "ok", "project": "aurora"}
