# Python FastAPI 後端架構指南

## 目錄
1. [項目結構](#項目結構)
2. [技術棧](#技術棧)
3. [核心概念](#核心概念)
4. [開發規範](#開發規範)
5. [常用命令](#常用命令)

---

## 項目結構

```
backend/
├── app/
│   ├── __init__.py
│   ├── main.py                          # 應用入口，FastAPI 初始化
│   ├── config.py                        # 配置管理
│   ├── database.py                      # 數據庫連接和會話
│   ├── dependencies.py                  # 依賴注入
│   ├── security.py                      # 安全相關（JWT、密碼等）
│   │
│   ├── modules/                         # 功能模塊
│   │   ├── __init__.py
│   │   │
│   │   ├── auth/
│   │   │   ├── __init__.py
│   │   │   ├── router.py                # API 路由
│   │   │   ├── schema.py                # Pydantic 模型（請求/響應）
│   │   │   ├── models.py                # SQLAlchemy 模型
│   │   │   ├── service.py               # 業務邏輯
│   │   │   ├── security.py              # JWT、密碼工具
│   │   │   └── dependencies.py          # 路由依賴
│   │   │
│   │   ├── users/
│   │   │   ├── __init__.py
│   │   │   ├── router.py
│   │   │   ├── schema.py
│   │   │   ├── models.py
│   │   │   ├── service.py
│   │   │   └── dependencies.py
│   │   │
│   │   ├── groups/
│   │   │   ├── __init__.py
│   │   │   ├── router.py
│   │   │   ├── schema.py
│   │   │   ├── models.py
│   │   │   ├── service.py
│   │   │   ├── members_service.py       # 成員管理
│   │   │   └── dependencies.py
│   │   │
│   │   ├── transactions/
│   │   │   ├── __init__.py
│   │   │   ├── router.py
│   │   │   ├── schema.py
│   │   │   ├── models.py
│   │   │   ├── service.py
│   │   │   └── dependencies.py
│   │   │
│   │   ├── splits/
│   │   │   ├── __init__.py
│   │   │   ├── router.py
│   │   │   ├── schema.py
│   │   │   ├── models.py
│   │   │   ├── service.py
│   │   │   ├── strategies/               # 分帳策略
│   │   │   │   ├── __init__.py
│   │   │   │   ├── base.py
│   │   │   │   ├── equal_split.py
│   │   │   │   ├── percentage_split.py
│   │   │   │   ├── amount_split.py
│   │   │   │   └── custom_split.py
│   │   │   └── dependencies.py
│   │   │
│   │   └── settlements/
│   │       ├── __init__.py
│   │       ├── router.py
│   │       ├── schema.py
│   │       ├── models.py
│   │       ├── service.py
│   │       ├── calculator.py             # 結算計算邏輯
│   │       └── dependencies.py
│   │
│   ├── common/                          # 通用組件
│   │   ├── __init__.py
│   │   ├── exception.py                 # 自定義異常
│   │   ├── response.py                  # 統一響應格式
│   │   ├── middleware.py                # 中間件
│   │   ├── logger.py                    # 日誌配置
│   │   └── redis.py                     # Redis 客戶端
│   │
│   ├── models/                          # 共享數據庫模型
│   │   ├── __init__.py
│   │   └── base.py                      # 基類模型
│   │
│   └── utils/                           # 工具函數
│       ├── __init__.py
│       ├── validators.py                # 驗證函數
│       ├── formatters.py                # 格式化函數
│       ├── cache.py                     # 緩存工具
│       ├── currency.py                  # 貨幣工具
│       └── constants.py                 # 常量定義
│
├── migrations/                          # Alembic 數據庫遷移
│   ├── versions/
│   ├── env.py
│   ├── script.py.mako
│   └── alembic.ini
│
├── tests/                               # 測試文件
│   ├── __init__.py
│   ├── conftest.py                      # pytest 配置
│   ├── unit/
│   │   ├── test_auth.py
│   │   ├── test_groups.py
│   │   └── test_transactions.py
│   └── integration/
│       ├── test_api.py
│       └── test_workflows.py
│
├── requirements.txt                     # Python 依賴
├── .env.example                         # 環境變量示例
├── .env                                 # 本地環境變量
├── .gitignore
├── Dockerfile
├── docker-compose.yml
└── README.md
```

---

## 技術棧

### 框架和工具
| 工具 | 版本 | 用途 |
|------|------|------|
| Python | 3.10+ | 運行時 |
| FastAPI | 0.100+ | Web 框架 |
| Uvicorn | 0.20+ | ASGI 伺服器 |
| SQLAlchemy | 2+ | ORM |
| Pydantic | 2+ | 數據驗證 |
| PostgreSQL | 13+ | 數據庫 |
| Redis | 6+ | 緩存 |
| Alembic | 1.10+ | 數據庫遷移 |
| PyJWT | 2+ | JWT 認證 |
| passlib | 1.7+ | 密碼加密 |
| python-dotenv | 1+ | 環境變量 |
| loguru | 0.7+ | 日誌記錄 |
| pytest | 7+ | 單元測試 |

---

## 核心概念

### 1. FastAPI 應用初始化

```python
# app/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from app.database import engine, Base
from app.common.middleware import LoggingMiddleware
from app.modules.auth import router as auth_router
from app.modules.users import router as users_router
from app.modules.groups import router as groups_router
from app.modules.transactions import router as transactions_router
from app.modules.settlements import router as settlements_router

# 創建數據庫表
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.app_name,
    description="多人記帳分帳應用 API",
    version="1.0.0"
)

# CORS 配置
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 自定義中間件
app.add_middleware(LoggingMiddleware)

# 注冊路由
app.include_router(auth_router, prefix="/api/v1/auth", tags=["auth"])
app.include_router(users_router, prefix="/api/v1/users", tags=["users"])
app.include_router(groups_router, prefix="/api/v1/groups", tags=["groups"])
app.include_router(transactions_router, prefix="/api/v1/transactions", tags=["transactions"])
app.include_router(settlements_router, prefix="/api/v1/settlements", tags=["settlements"])

@app.get("/health")
def health_check():
    return {"status": "ok"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
```

### 2. 配置管理

```python
# app/config.py
from pydantic_settings import BaseSettings
from typing import List

class Settings(BaseSettings):
    app_name: str = "ExpenseSharing"
    debug: bool = False
    
    # 數據庫
    database_url: str = "postgresql://user:password@localhost/expense_sharing"
    
    # Redis
    redis_url: str = "redis://localhost:6379"
    
    # JWT
    secret_key: str = "your-secret-key-change-in-production"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    
    # CORS
    allowed_origins: List[str] = ["http://localhost:5173", "http://localhost:3000"]
    
    # 日誌
    log_level: str = "INFO"
    
    class Config:
        env_file = ".env"
        case_sensitive = False

settings = Settings()
```

### 3. 數據庫配置

```python
# app/database.py
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from app.config import settings

engine = create_engine(
    settings.database_url,
    pool_pre_ping=True,
    pool_size=20,
    max_overflow=40
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
```

### 4. Pydantic 模型（Schema）

```python
# app/modules/auth/schema.py
from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime

class LoginRequest(BaseModel):
    username: str = Field(..., min_length=3, max_length=100)
    password: str = Field(..., min_length=6, max_length=100)

class LoginResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: 'UserResponse'

class RegisterRequest(BaseModel):
    username: str = Field(..., min_length=3, max_length=100)
    email: EmailStr
    password: str = Field(..., min_length=6, max_length=100)
    display_name: Optional[str] = None

class RegisterResponse(BaseModel):
    id: str
    username: str
    email: str
    display_name: Optional[str]
    created_at: datetime

class UserResponse(BaseModel):
    id: str
    username: str
    email: str
    display_name: Optional[str]
    avatar_url: Optional[str]
    
    class Config:
        from_attributes = True
```

### 5. SQLAlchemy 模型

```python
# app/modules/auth/models.py
from sqlalchemy import Column, String, DateTime, Boolean
from sqlalchemy.sql import func
from app.models.base import Base
import uuid

class User(Base):
    __tablename__ = "users"
    
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    username = Column(String(100), unique=True, nullable=False, index=True)
    email = Column(String(100), unique=True, nullable=False, index=True)
    password_hash = Column(String(255), nullable=False)
    display_name = Column(String(100))
    avatar_url = Column(String(255))
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    
    def __repr__(self):
        return f"<User {self.username}>"
```

### 6. 業務邏輯層

```python
# app/modules/auth/service.py
from sqlalchemy.orm import Session
from app.modules.auth.models import User
from app.modules.auth.security import hash_password, verify_password
from datetime import datetime, timedelta
from app.config import settings
import jwt

class AuthService:
    def __init__(self, db: Session):
        self.db = db
    
    def register(self, username: str, email: str, password: str, display_name: str = None) -> User:
        # 檢查用戶是否已存在
        existing_user = self.db.query(User).filter(
            (User.username == username) | (User.email == email)
        ).first()
        
        if existing_user:
            raise ValueError("用戶名或郵箱已存在")
        
        # 創建新用戶
        user = User(
            username=username,
            email=email,
            password_hash=hash_password(password),
            display_name=display_name
        )
        
        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)
        
        return user
    
    def authenticate_user(self, username: str, password: str) -> User:
        user = self.db.query(User).filter(User.username == username).first()
        
        if not user or not verify_password(password, user.password_hash):
            raise ValueError("用戶名或密碼錯誤")
        
        return user
    
    def create_access_token(self, user_id: str) -> str:
        expire = datetime.utcnow() + timedelta(minutes=settings.access_token_expire_minutes)
        to_encode = {"sub": user_id, "exp": expire}
        
        encoded_jwt = jwt.encode(
            to_encode,
            settings.secret_key,
            algorithm=settings.algorithm
        )
        
        return encoded_jwt
```

### 7. 路由定義

```python
# app/modules/auth/router.py
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.modules.auth import schema, service
from app.common.response import ResponseModel

router = APIRouter()

@router.post("/register", response_model=ResponseModel[schema.RegisterResponse])
async def register(
    request: schema.RegisterRequest,
    db: Session = Depends(get_db)
):
    """用戶註冊"""
    try:
        auth_service = service.AuthService(db)
        user = auth_service.register(
            username=request.username,
            email=request.email,
            password=request.password,
            display_name=request.display_name
        )
        
        return ResponseModel(
            code=200,
            message="註冊成功",
            data=schema.RegisterResponse.from_orm(user)
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/login", response_model=ResponseModel[schema.LoginResponse])
async def login(
    request: schema.LoginRequest,
    db: Session = Depends(get_db)
):
    """用戶登錄"""
    try:
        auth_service = service.AuthService(db)
        user = auth_service.authenticate_user(request.username, request.password)
        
        access_token = auth_service.create_access_token(user.id)
        
        return ResponseModel(
            code=200,
            message="登錄成功",
            data=schema.LoginResponse(
                access_token=access_token,
                user=schema.UserResponse.from_orm(user)
            )
        )
    except ValueError as e:
        raise HTTPException(status_code=401, detail=str(e))
```

### 8. 依賴注入

```python
# app/dependencies.py
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthCredentials
from sqlalchemy.orm import Session
from app.database import get_db
from app.modules.auth.models import User
from app.config import settings
import jwt

security = HTTPBearer()

def get_current_user(
    credentials: HTTPAuthCredentials = Depends(security),
    db: Session = Depends(get_db)
) -> User:
    """獲取當前認證用戶"""
    token = credentials.credentials
    
    try:
        payload = jwt.decode(
            token,
            settings.secret_key,
            algorithms=[settings.algorithm]
        )
        user_id: str = payload.get("sub")
        
        if user_id is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid token"
            )
    except jwt.ExpiredSignatureError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token expired"
        )
    except jwt.InvalidTokenError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token"
        )
    
    user = db.query(User).filter(User.id == user_id).first()
    
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found"
        )
    
    return user
```

### 9. 統一響應格式

```python
# app/common/response.py
from pydantic import BaseModel
from typing import TypeVar, Generic, Optional, List

T = TypeVar('T')

class ResponseModel(BaseModel, Generic[T]):
    code: int
    message: str
    data: Optional[T] = None
    timestamp: Optional[str] = None
    
    class Config:
        json_schema_extra = {
            "example": {
                "code": 200,
                "message": "success",
                "data": {},
                "timestamp": "2026-04-10T10:30:00Z"
            }
        }

class PaginatedResponse(BaseModel, Generic[T]):
    items: List[T]
    total: int
    page: int
    page_size: int
    total_pages: int
```

### 10. 異常處理

```python
# app/common/exception.py
from fastapi import HTTPException, status

class BusinessException(HTTPException):
    """業務邏輯異常"""
    def __init__(self, detail: str, status_code: int = status.HTTP_400_BAD_REQUEST):
        super().__init__(status_code=status_code, detail=detail)

class UnauthorizedException(HTTPException):
    """未授權異常"""
    def __init__(self, detail: str = "Unauthorized"):
        super().__init__(status_code=status.HTTP_401_UNAUTHORIZED, detail=detail)

class ForbiddenException(HTTPException):
    """禁止訪問異常"""
    def __init__(self, detail: str = "Forbidden"):
        super().__init__(status_code=status.HTTP_403_FORBIDDEN, detail=detail)

class NotFoundException(HTTPException):
    """資源不存在異常"""
    def __init__(self, detail: str = "Not found"):
        super().__init__(status_code=status.HTTP_404_NOT_FOUND, detail=detail)
```

---

## 開發規範

### 命名規範
- **模塊文件**：snake_case (e.g., `auth_service.py`)
- **類**：PascalCase (e.g., `AuthService`)
- **函數/變量**：snake_case (e.g., `get_user_by_id`)
- **常量**：UPPER_SNAKE_CASE (e.g., `DEFAULT_PAGE_SIZE`)

### 代碼風格

- 使用 **Black** 進行代碼格式化
- 使用 **Flake8** 進行代碼檢查
- 使用 **isort** 整理 imports
- 遵循 PEP 8 風格指南

### 環境變量

```env
# .env
DATABASE_URL=postgresql://user:password@localhost/expense_sharing
REDIS_URL=redis://localhost:6379
SECRET_KEY=your-secret-key-here
DEBUG=True
LOG_LEVEL=INFO
```

### 數據庫遷移

```bash
# 創建新遷移
alembic revision --autogenerate -m "Add new table"

# 執行遷移
alembic upgrade head

# 回滾遷移
alembic downgrade -1
```

---

## 常用命令

```bash
# 安裝依賴
pip install -r requirements.txt

# 創建虛擬環境
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# 本地開發服務器
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# 運行測試
pytest

# 運行特定測試
pytest tests/unit/test_auth.py

# 代碼檢查和格式化
black app
flake8 app
isort app

# 數據庫遷移
alembic upgrade head
alembic downgrade -1

# 構建 Docker 鏡像
docker build -t expense-sharing-api .

# 運行 Docker 容器
docker run -p 8000:8000 expense-sharing-api
```

---

## 更新日誌

- **2026-04-10**: Python FastAPI 後端架構完整文檔
