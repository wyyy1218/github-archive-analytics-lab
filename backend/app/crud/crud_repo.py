from sqlalchemy.orm import Session
from sqlalchemy import text

class CRUDRepo:
    # ... 现有方法 ...

    def get_repo_cross_pollination(self, db: Session, repo_id: int):
        sql_query = text("""
            WITH current_repo_devs AS (
                -- 1. 锁定当前仓库的活跃开发者
                SELECT DISTINCT actor_id 
                FROM events 
                WHERE repo_id = :repo_id
                LIMIT 100
            ),
            other_activities AS (
                -- 2. 找到这些开发者活跃的其他仓库及其 Topic
                SELECT 
                    rt.topic_name,
                    COUNT(DISTINCT e.actor_id) as dev_count
                FROM events e
                JOIN repo_topics rt ON e.repo_id = rt.repo_id
                WHERE e.actor_id IN (SELECT actor_id FROM current_repo_devs)
                  AND e.repo_id != :repo_id  -- 排除当前仓库自身
                GROUP BY rt.topic_name
            )
            -- 3. 输出最相关的跨界领域
            SELECT topic_name, dev_count
            FROM other_activities
            ORDER BY dev_count DESC
            LIMIT 10;
        """)
        
        result = db.execute(sql_query, {"repo_id": repo_id})
        return [
            {"topic": row.topic_name, "count": row.dev_count} 
            for row in result
        ]

repo_crud = CRUDRepo()