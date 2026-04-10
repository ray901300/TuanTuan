from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from app.config import settings
from app.database import engine, Base
from app.modules.auth.router import router as auth_router
from app.modules.groups.router import router as groups_router
from app.modules.transactions.router import router as transactions_router
from app.modules.settlements.router import router as settlements_router
from loguru import logger

# 初始化日誌
logger.remove()
logger.add(
    lambda msg: print(msg, end=""),
    colorize=True,
    format=settings.log_format,
    level=settings.log_level
)

# 創建數據庫表
Base.metadata.create_all(bind=engine)

@asynccontextmanager
async def lifespan(app: FastAPI):
    """應用生命週期管理"""
    logger.info("應用啟動")
    yield
    logger.info("應用關閉")

# 創建 FastAPI 應用
app = FastAPI(
    title=settings.app_name,
    description="多人記帳分帳應用 API",
    version=settings.app_version,
    lifespan=lifespan
)

# CORS 中間件
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 註冊路由
app.include_router(auth_router, prefix="/api/v1/auth", tags=["authentication"])
app.include_router(groups_router, prefix="/api/v1/groups", tags=["groups"])
app.include_router(transactions_router, prefix="/api/v1/transactions", tags=["transactions"])
app.include_router(settlements_router, prefix="/api/v1/settlements", tags=["settlements"])

@app.get("/health")
async def health_check():
    """健康檢查"""
    return {
        "status": "ok",
        "service": settings.app_name,
        "version": settings.app_version
    }

@app.get("/")
async def root():
    """根路由"""
    return {
        "message": "歡迎使用多人記帳分帳應用 API",
        "docs": "/docs",
        "openapi_schema": "/openapi.json"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000,
        reload=settings.debug,
        log_level=settings.log_level.lower()
    )
