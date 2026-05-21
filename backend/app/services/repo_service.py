from sqlalchemy.orm import Session, joinedload
from app.models.repository import Repository, RepositoryDetail, RepoTopic, RepoBranch
from app.models.relation import RepoContributor
from app.models.user import User
from sqlalchemy import text

class RepoService:
    @staticmethod
    def get_repo_by_name(db: Session, full_name: str):
        # 使用 joinedload 减少数据库查询次数（1次查询搞定所有关联）
        repo = db.query(Repository).options(
            joinedload(Repository.detail),
            joinedload(Repository.contributors).joinedload(RepoContributor.user)
        ).filter(Repository.full_name == full_name).first()
        return repo
    
    @staticmethod
    def get_top_starred_repos(db: Session, limit: int = 500):
        """
        获取 Star 数量最高的前 N 个仓库
        """
        from app.models.repository import RepositoryDetail
        # 核心逻辑：从仓库基础表出发，JOIN 详情表，按 stargazers_count 倒序排列
        return db.query(Repository).join(RepositoryDetail).order_by(
            RepositoryDetail.stargazers_count.desc()
        ).limit(limit).all()
    
    @staticmethod
    def get_related_repos(db: Session, repo_id: int, limit: int = 5):
        # 注意：这里将 e2.actor_login 改为 e2.actor_id 或你表里实际存在的用户标识字段
        query = text("""
            SELECT 
                r.repo_id, 
                r.full_name, 
                COUNT(DISTINCT e2.actor_id) as overlap_count,
                rd.stargazers_count
            FROM events e1
            JOIN events e2 ON e1.actor_id = e2.actor_id
            JOIN repositories r ON e2.repo_id = r.repo_id
            LEFT JOIN repositories_detail rd ON r.repo_id = rd.repo_id
            WHERE e1.repo_id = :repo_id 
              AND e2.repo_id != :repo_id
            GROUP BY r.repo_id, r.full_name, rd.stargazers_count
            ORDER BY overlap_count DESC, rd.stargazers_count DESC
            LIMIT :limit
        """)
        result = db.execute(query, {"repo_id": repo_id, "limit": limit})
        return result.fetchall()