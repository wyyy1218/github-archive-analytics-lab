from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.core.config import settings

engine = create_engine(settings.DATABASE_URL, pool_pre_ping=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


# --- 实验室业务库引擎 ---
engine_lab = create_engine(settings.DATABASE_URL_LAB, pool_pre_ping=True)
SessionLab = sessionmaker(autocommit=False, autoflush=False, bind=engine_lab)
# 创建数据库会话的依赖项
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# 定义依赖项：获取实验室库 Session
def get_lab_db():
    db = SessionLab()
    try:
        yield db
    finally:
        db.close()