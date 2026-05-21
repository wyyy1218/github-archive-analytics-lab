from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.services.repo_service import RepoService
from app.schemas.pull_request import PullRequest
from app.models.repository import Repository, RepositoryDetail, RepoTopic, RepoBranch
from app.models.relation import RepoContributor
from app.schemas.repository import RepoFullOut, RepoRankOut, RelatedRepoOut
from typing import List
from sqlalchemy import text
from app.crud.crud_repo import repo_crud

router = APIRouter()

# --- 1. 静态路径或特定路径必须放在最上面 ---
@router.get("/top/stars", response_model=List[RepoRankOut])
def get_popular_repos(db: Session = Depends(get_db), limit: int = 500):
    repos = RepoService.get_top_starred_repos(db, limit=limit)
    return [
        {
            "repo_id": r.repo_id,
            "full_name": r.full_name,
            "stargazers_count": r.detail.stargazers_count if r.detail else 0,
            "language": r.detail.language if r.detail else "Unknown"
        } for r in repos
    ]

@router.get("/{repo_id}/developer-footprints")
async def get_developer_footprints(repo_id: int, db: Session = Depends(get_db)):
    """
    【开发者足迹】后端实现：
    1. 锁定当前项目贡献前5的开发者 (repo_contributors)
    2. 追踪这些开发者在其他仓库的活跃度 (events)
    """
    sql_query = text("""
        WITH TopDevs AS (
            -- 找到当前仓库贡献最高的前 5 个人
            SELECT user_id, login 
            FROM repo_contributors 
            WHERE repo_id = :rid 
            ORDER BY contributions DESC 
            LIMIT 5
        ),
        OtherActivities AS (
            -- 查找这些人在非当前仓库的活动记录
            SELECT 
                e.repo_id,
                r.full_name as repo_name,
                COUNT(e.event_id) as activity_count,
                COUNT(DISTINCT e.actor_id) as overlap_count,
                GROUP_CONCAT(DISTINCT d.login) as shared_dev_logins
            FROM events e
            JOIN TopDevs d ON e.actor_id = d.user_id
            JOIN repositories r ON e.repo_id = r.repo_id
            WHERE e.repo_id != :rid
            GROUP BY e.repo_id, r.full_name
            ORDER BY activity_count DESC
            LIMIT 6
        )
        SELECT * FROM OtherActivities;
    """)

    try:
        result = db.execute(sql_query, {"rid": repo_id}).fetchall()
        
        # 格式化输出
        return [
            {
                "repo_name": row[1],
                "activity_score": row[2],
                "dev_overlap": row[3],
                "dev_names": row[4].split(',') if row[4] else []
            } for row in result
        ]
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"数据库查询失败: {str(e)}")

@router.get("/{repo_id}/related", response_model=List[RelatedRepoOut])
def get_related_repositories(repo_id: int, db: Session = Depends(get_db)):
    """
    获取与当前仓库具有共同开发者最多的相关仓库
    """
    related = RepoService.get_related_repos(db, repo_id=repo_id)
    # 将查询结果转换为 Pydantic 模型要求的格式
    return [
        {
            "repo_id": r.repo_id,
            "full_name": r.full_name,
            "overlap_count": r.overlap_count,
            "stargazers_count": r.stargazers_count or 0
        } for r in related
    ]  

@router.get("/{repo_id}/cross-pollination")
async def get_cross_pollination(repo_id: int, db: Session = Depends(get_db)):
    data = repo_crud.get_repo_cross_pollination(db, repo_id)
    if not data:
        # 如果没有真实数据，返回一些模拟数据方便你调试前端样式
        return [
            {"topic": "machine-learning", "count": 15},
            {"topic": "typescript", "count": 12},
            {"topic": "docker", "count": 8},
            {"topic": "react", "count": 5}
        ]
    return data


# --- 2. 带有动态参数的路径放在下面 ---
@router.get("/{owner}/{name}", response_model=RepoFullOut)
def get_repo_details(owner: str, name: str, db: Session = Depends(get_db)):
    full_name = f"{owner}/{name}"
    # 使用 joinedload 预加载关联数据以提高性能
    repo = db.query(Repository).filter(Repository.full_name == full_name).first()
    
    if not repo:
        raise HTTPException(status_code=404, detail="Repository not found in database")
    
    # 构造返回结构
    return {
        "repo_id": repo.repo_id,
        "full_name": repo.full_name,
        "owner_login": repo.owner_login,
        "repo_url": repo.repo_url,
        
        "detail": {
            "description": repo.detail.description if repo.detail else None,
            "stargazers_count": repo.detail.stargazers_count if repo.detail else 0,
            "forks_count": repo.detail.forks_count if repo.detail else 0,
            "language": repo.detail.language if repo.detail else None,
            "license_name": repo.detail.license_name if repo.detail else None,
            "open_issues_count": repo.detail.open_issues_count if repo.detail else 0,
            "updated_at": repo.detail.updated_at if repo.detail else None,
        },
        # 提取话题名称列表 (image_b04986.png)
        "topics": [t.topic_name for t in repo.topics],
        # 提取贡献者信息 (image_b049e3.png)
        "contributors": [
            {
                "login": c.user.login if c.user else "Unknown",
                "avatar_url": c.user.avatar_url if c.user else None,
                "contributions": c.contributions
            } for c in repo.contributors[:10]  # 取前10个
        ]
    }

@router.get("/{owner}/{name}/events", response_model=List[dict])
def get_repo_events(owner: str, name: str, db: Session = Depends(get_db), limit: int = 500):
    full_name = f"{owner}/{name}"
    repo = db.query(Repository).filter(Repository.full_name == full_name).first()
    
    if not repo:
        raise HTTPException(status_code=404, detail="Repository not found")
    
    # 获取最近 10 条事件
    events = repo.events[:limit]
    
    return [
        {
            "user_login": e.actor.login if e.actor else "Unknown",
            "user_avatar": e.actor.avatar_url if e.actor else "",
            "type": e.event_type.replace('Event', ''), # 例如 WatchEvent -> Watch
            "created_at": e.created_at.strftime("%Y-%m-%d %H:%M")
        } for e in events
    ]

# app/api/v1/endpoints/repos.py
@router.get("/{owner}/{repo}/pulls", response_model=list[PullRequest])
def get_repo_pulls(owner: str, repo: str, limit: int = 500, db: Session = Depends(get_db)):
    full_name = f"{owner}/{repo}"
    # 查询仓库
    repository = db.query(Repository).filter(Repository.full_name == full_name).first()
    
    if not repository:
        return []
    
    # 这里的 repository.pull_requests 是 SQLAlchemy 的关系对象
    # FastAPI 会根据 response_model=list[PullRequest] 自动把它们转为 JSON
    return repository.pull_requests[:limit]
