import os
from pydantic_settings import BaseSettings
from typing import List

class Settings(BaseSettings):
    """應用配置"""
    
    # 基本配置
    app_name: str = "ExpenseSharing"
    app_version: str = "1.0.0"
    debug: bool = False
    
    # 數據庫配置
    database_url: str = "postgresql://expense_user:expense_password@localhost/expense_sharing"
    database_echo: bool = False
    
    # Redis 配置
    redis_url: str = "redis://localhost:6379/0"
    
    # JWT 配置
    secret_key: str = "your-super-secret-key-change-in-production"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    refresh_token_expire_days: int = 7
    
    # CORS 配置
    allowed_origins: List[str] = ["http://localhost:5173", "http://localhost:3000", "http://127.0.0.1:5173"]
    
    # 日誌配置
    log_level: str = "INFO"
    log_format: str = "<level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - <level>{message}</level>"
    
    # 應用配置
    max_upload_size: int = 5 * 1024 * 1024  # 5MB
    
    class Config:
        env_file = ".env"
        case_sensitive = False
        extra = "allow"

settings = Settings()
