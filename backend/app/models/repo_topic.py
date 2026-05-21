# app/models/repo_topic.py
from sqlalchemy import Column, String, BigInteger, ForeignKey, DateTime
from app.db.base_class import Base
from sqlalchemy.orm import relationship

class RepoTopic(Base):
    __tablename__ = "repo_topics"

    repo_id = Column(BigInteger, ForeignKey("repositories.repo_id"), primary_key=True)
    topic_name = Column(String(100), primary_key=True)
    fetched_at = Column(DateTime)

    repository = relationship("Repository", back_populates="topics")