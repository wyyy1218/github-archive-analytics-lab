import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.v1.api import api_router
from app.models.user import User
from app.models.event import Event
from app.models.pull_request import PullRequest  # 必须先于 Repository 导入
from app.models.repository import Repository, RepositoryDetail, RepoTopic, RepoBranch
from app.models.relation import RepoContributor
from app.api.v1.endpoints import stats
from app.models.lab import lab_models # 确保模型被导入
from app.db.session import engine


app = FastAPI(
    title="GitHub Analyzer API",
    description="后端 API 服务，支持仓库排行、详情查询及搜索功能",
    version="1.0.0"
)

lab_models.Base.metadata.create_all(bind=engine)

# ==================== CORS 配置开始 ====================
# 定义允许访问后端的源（域名列表）
origins = [
    "http://localhost",
    "http://localhost:8000",
    "http://127.0.0.1",
    "http://127.0.0.1:8000",
    "http://127.0.0.1:5500",  # 常见的 Live Server 端口
    "*",                     # 在开发阶段允许所有来源，方便调试
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,           # 允许跨域请求的来源列表
    allow_credentials=True,          # 允许携带 Cookie
    allow_methods=["*"],             # 允许所有的请求方法 (GET, POST, PUT, DELETE等)
    allow_headers=["*"],             # 允许所有的请求头
)
# ==================== CORS 配置结束 ====================

# 挂载 API 路由
app.include_router(api_router, prefix="/api/v1")

app.include_router(stats.router, prefix="/stats", tags=["stats"])

@app.get("/")
def root():
    return {"message": "GitHub Analyzer API is running!"}
