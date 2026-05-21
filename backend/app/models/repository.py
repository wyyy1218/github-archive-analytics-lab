from sqlalchemy import Column, BigInteger, String, Text, ForeignKey, Integer, Boolean, DateTime
from sqlalchemy.orm import relationship
from app.db.base_class import Base
from app.models.repo_topic import RepoTopic

class Repository(Base):
    __tablename__ = "repositories"

    repo_id = Column(BigInteger, primary_key=True, nullable=False)
    full_name = Column(String(255), unique=True, index=True, nullable=False)
    repo_url = Column(Text)  # 对应 image_b04966.png 的 text 类型
    owner_login = Column(String(255))
    repo_name = Column(String(255))

    # --- 关联关系 ---
    # 1对1: 详情
    detail = relationship("RepositoryDetail", back_populates="repository", uselist=False)
    # 1对多: 话题
    topics = relationship("RepoTopic", back_populates="repository")
    # 1对多: 分支
    branches = relationship("RepoBranch", back_populates="repository")
    # 多对多/中间表: 贡献者 (模型位于 relation.py)
    contributors = relationship("RepoContributor", back_populates="repo")

    #events = relationship("Event", back_populates="repo", order_by="desc(Event.created_at)")

    events = relationship("Event", back_populates="repo")

    pull_requests = relationship("PullRequest", back_populates="repository", order_by="desc(PullRequest.created_at)")

class RepositoryDetail(Base):
    __tablename__ = "repositories_detail"

    
    full_name = Column(String(255), primary_key=True) 
    repo_id = Column(BigInteger, ForeignKey("repositories.repo_id"))
    description = Column(Text)
    stargazers_count = Column(Integer, default=0)
    forks_count = Column(Integer, default=0)
    license_name = Column(String(100))
    language = Column(String(100))
    created_at = Column(DateTime)
    updated_at = Column(DateTime)
    is_private = Column(Boolean, default=False)
    open_issues_count = Column(Integer, default=0)

    # 修正 back_populates 名称，使其与 Repository 类对应
    repository = relationship("Repository", back_populates="detail")


class RepoBranch(Base):
    __tablename__ = "repo_branches"

    
    commit_sha = Column(String(100), primary_key=True)
    repo_id = Column(BigInteger, ForeignKey("repositories.repo_id"))
    branch_name = Column(String(255))
    commit_url = Column(String(500))
    protected = Column(Boolean, default=False)

    repository = relationship("Repository", back_populates="branches")