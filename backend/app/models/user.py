from sqlalchemy import Column, BigInteger, String, Text, Integer, DateTime
from sqlalchemy.orm import relationship
from app.db.base_class import Base

class User(Base):
    __tablename__ = "users"

    user_id = Column(BigInteger, primary_key=True)
    login = Column(String(255), unique=True, index=True)
    avatar_url = Column(Text)  # 之前修正过的长文本
    profile_url = Column(String(500))

    # 关联贡献记录
    contribution_records = relationship("RepoContributor", back_populates="user")
    events = relationship("Event", back_populates="actor")