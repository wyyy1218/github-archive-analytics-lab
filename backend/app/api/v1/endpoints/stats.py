# app/api/v1/endpoints/stats.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func, text
from app.db.session import get_db
from app.models.event import Event
from app.models.user import User
from app.models.repo_topic import RepoTopic
from app.models.repository import Repository

router = APIRouter()

@router.get("/summary")
def get_dashboard_stats(db: Session = Depends(get_db)):
    # 1. 开发者贡献 Top 10
    # 注意：根据你的截图，Event 对应属性应为 event_id
    top_developers = db.query(
        User.login, 
        func.count(Event.event_id).label('contributions') 
    ).join(Event, Event.actor_id == User.user_id)\
     .group_by(User.login)\
     .order_by(func.count(Event.event_id).desc())\
     .limit(10).all()

    # 2. 事件类型分布
    # 注意：截图显示字段名为 event_type
    event_distribution = db.query(
        Event.event_type, 
        func.count(Event.event_id).label('count')
    ).group_by(Event.event_type).all()

    # 3. 24小时活跃趋势 (按小时分组)
    active_trend = db.query(
        func.hour(Event.created_at).label('hour'),
        func.count(Event.event_id).label('count')
    ).group_by('hour').order_by('hour').all()

    return {
        "top_developers": [{"login": d[0], "count": d[1]} for d in top_developers],
        "event_distribution": [{"type": e[0], "value": e[1]} for e in event_distribution],
        "trend": [{"time": t[0], "value": t[1]} for t in active_trend]
    }

@router.get("/topics-distribution")
def get_topics_distribution(db: Session = Depends(get_db)):
    # 统计每个 Topic 出现的频率，取前 15 名
    topics_stats = db.query(
        RepoTopic.topic_name,
        func.count(RepoTopic.repo_id).label('count')
    ).group_by(RepoTopic.topic_name)\
     .order_by(func.count(RepoTopic.repo_id).desc())\
     .limit(500).all()
    
    return [{"name": t[0], "value": t[1]} for t in topics_stats]

@router.get("/raw/{table_name}")
def get_raw_table_data(
    table_name: str, 
    limit: int = 50, 
    offset: int = 0,  # 👈 新增参数
    db: Session = Depends(get_db)
):
    # 白名单增加到 11 张表
    allowed_tables = [
        "events", "repositories", "users", "repositories_detail", "repo_topics",
        "pull_requests", "users_detail", "repo_branches", "repo_contributors", "stargazers", "user_follows"
    ]
    if table_name not in allowed_tables:
        raise HTTPException(status_code=403, detail="Table not whitelisted")

    # 使用 limit 和 offset 实现标准分页
    query = text(f"SELECT * FROM {table_name} LIMIT :limit OFFSET :offset")
    result = db.execute(query, {"limit": limit, "offset": offset})
    
    return [dict(row._mapping) for row in result.fetchall()]