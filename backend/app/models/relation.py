from sqlalchemy import Column, BigInteger, String, Integer, ForeignKey
from sqlalchemy.orm import relationship
from app.db.base_class import Base

class RepoContributor(Base):
    __tablename__ = "repo_contributors"

    # 联合主键或独立主键
    repo_id = Column(BigInteger, ForeignKey("repositories.repo_id"), primary_key=True)
    user_id = Column(BigInteger, ForeignKey("users.user_id"), primary_key=True)
    contributions = Column(Integer, default=0)

    # 这样我们可以通过 contributor.user.avatar_url 直接拿到头像
    repo = relationship("Repository", back_populates="contributors")
    user = relationship("User", back_populates="contribution_records")