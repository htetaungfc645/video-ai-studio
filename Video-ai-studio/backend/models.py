from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Boolean
from sqlalchemy.orm import declarative_base, relationship
from datetime import datetime

Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    id         = Column(Integer, primary_key=True)
    email      = Column(String, unique=True, index=True)
    hashed_pw  = Column(String)
    credits    = Column(Integer, default=100)
    is_pro     = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    jobs       = relationship("Job", back_populates="user")

class Job(Base):
    __tablename__ = "jobs"
    id          = Column(Integer, primary_key=True)
    user_id     = Column(Integer, ForeignKey("users.id"))
    tool        = Column(String)          # asr / edit / tts / ...
    status      = Column(String, default="pending")  # pending/running/done/failed
    input_path  = Column(String)
    output_path = Column(String)
    result_json = Column(String)          # JSON string
    cost        = Column(Integer, default=1)
    created_at  = Column(DateTime, default=datetime.utcnow)
    user        = relationship("User", back_populates="jobs")