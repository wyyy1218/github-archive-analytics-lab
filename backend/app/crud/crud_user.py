from sqlalchemy.orm import Session
from sqlalchemy import text

class CRUDUser:
    # ... 其他方法 ...

    def get_developer_velocity(self, db: Session, limit: int = 10):
        # 编写原生 SQL 字符串
        sql_query = text("""
            WITH current_period AS (
                SELECT actor_id, COUNT(event_id) as current_count
                FROM events
                WHERE created_at >= NOW() - INTERVAL 7 DAY
                GROUP BY actor_id
            ),
            previous_period AS (
                SELECT actor_id, COUNT(event_id) as prev_count
                FROM events
                WHERE created_at >= NOW() - INTERVAL 14 DAY 
                  AND created_at < NOW() - INTERVAL 7 DAY
                GROUP BY actor_id
            )
            SELECT 
                u.login,
                u.avatar_url,
                COALESCE(c.current_count, 0) as current_val,
                COALESCE(p.prev_count, 0) as prev_val,
                CASE 
                    WHEN COALESCE(p.prev_count, 0) = 0 THEN 1.0 
                    ELSE (CAST(c.current_count AS FLOAT) - p.prev_count) / p.prev_count 
                END as velocity
            FROM users u
            JOIN current_period c ON u.user_id = c.actor_id
            LEFT JOIN previous_period p ON u.user_id = p.actor_id
            ORDER BY velocity DESC
            LIMIT :limit;
        """)
        
        # 执行查询
        result = db.execute(sql_query, {"limit": limit})
        
        # 将结果映射为字典列表供 API 返回
        return [
            {
                "username": row.login,
                "avatar": row.avatar_url,
                "current_activity": row.current_val,
                "prev_activity": row.prev_val,
                "velocity_rate": round(row.velocity, 2),
                "prediction": "Rising Star" if row.velocity > 0.5 else ("Slowing Down" if row.velocity < -0.3 else "Stable")
            } 
            for row in result
        ]

# 实例化
user_crud = CRUDUser()