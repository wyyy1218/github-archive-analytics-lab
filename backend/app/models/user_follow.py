# app/models/user_follow.py
from sqlalchemy import Column, BigInteger, ForeignKey
from app.db.base_class import Base

class UserFollow(Base):
    __tablename__ = "user_follows"
    
    # 根据数据库习惯，这通常是一个复合主键或有独立 ID
    # 这里假设存在 follow_id，或者直接定义两列
    follower_id = Column(BigInteger, ForeignKey("users.user_id"), primary_key=True)
    followee_id = Column(BigInteger, ForeignKey("users.user_id"), primary_key=True)