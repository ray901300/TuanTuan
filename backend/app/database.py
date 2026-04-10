from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy.pool import NullPool
from app.config import settings

engine_options = {
    "echo": settings.database_echo,
    "pool_pre_ping": True,
}

if settings.debug:
    engine_options["poolclass"] = NullPool
else:
    engine_options["pool_size"] = 20
    engine_options["max_overflow"] = 40

# 創建數據庫引擎
engine = create_engine(
    settings.database_url,
    **engine_options,
)

# 創建會話工廠
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# 創建基類
Base = declarative_base()

def get_db():
    """依賴注入：獲取數據庫會話"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
