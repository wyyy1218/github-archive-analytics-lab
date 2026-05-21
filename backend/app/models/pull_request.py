# app/models/pull_request.py
from sqlalchemy import Column, String, DateTime, BigInteger, ForeignKey, Text
from sqlalchemy.orm import relationship
from app.db.base_class import Base

class PullRequest(Base):
    __tablename__ = "pull_requests"

    github_pr_id = Column(BigInteger, primary_key=True, index=True)
    repo_id = Column(BigInteger, ForeignKey("repositories.repo_id"))
    user_id = Column(BigInteger, ForeignKey("users.user_id"))
    title = Column(Text)
    state = Column(String(20))  # 例如: 'open', 'closed', 'merged'
    created_at = Column(DateTime)
    updated_at = Column(DateTime)

    # 关联到仓库
    repository = relationship("Repository", back_populates="pull_requests")
    # 关联到提交者（User）
    author = relationship("User")