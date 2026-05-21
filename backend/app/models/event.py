# app/models/event.py
from sqlalchemy import Column, String, DateTime, BigInteger, ForeignKey
from sqlalchemy.orm import relationship
from app.db.base_class import Base

class Event(Base):
    __tablename__ = "events"

    event_id = Column(BigInteger, primary_key=True, index=True)
    event_type = Column(String(50))
    created_at = Column(DateTime)
    
    # 这里的 ForeignKey("users.user_id") 必须对应 User 里的主键
    actor_id = Column(BigInteger, ForeignKey("users.user_id"))
    repo_id = Column(BigInteger, ForeignKey("repositories.repo_id"))

    # 这里的 actor 必须对应 User.events 里的 back_populates
    actor = relationship("User", back_populates="events")
    repo = relationship("Repository", back_populates="events")