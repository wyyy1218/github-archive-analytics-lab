from fastapi import APIRouter
from app.api.v1.endpoints import repos
from app.api.v1.endpoints import stats
from app.api.v1.endpoints import users
from app.api.v1.lab import auth
from app.api.v1.lab import repositories as lab_repos
from app.api.v1.lab import issues as lab_issues

api_router = APIRouter()
# 确保 prefix 是 "/repos"，这样最终路径才是 /api/v1/repos/top/stars
api_router.include_router(repos.router, prefix="/repos", tags=["repositories"])
api_router.include_router(stats.router, prefix="/stats", tags=["stats"])
api_router.include_router(users.router, prefix="/users", tags=["user"])
api_router.include_router(auth.router, prefix="/lab/auth", tags=["Lab Auth"])

# Lab 功能 API（需要登录）
api_router.include_router(lab_repos.router, prefix="/lab/repos", tags=["Lab Repositories"])
api_router.include_router(lab_issues.router, prefix="/lab/repos", tags=["Lab Issues & PRs"])
from app.api.v1.lab import commits as lab_commits
api_router.include_router(lab_commits.router, prefix="/lab/repos", tags=["Lab Commits"])
from app.api.v1.lab import stats as lab_stats
api_router.include_router(lab_stats.router, prefix="/lab", tags=["Lab Statistics"])
from app.api.v1.lab import organizations as lab_orgs
api_router.include_router(lab_orgs.router, prefix="/lab/orgs", tags=["Lab Organizations"])
from app.api.v1.lab import admin as lab_admin
api_router.include_router(lab_admin.router, prefix="/lab/admin", tags=["Lab Admin"])