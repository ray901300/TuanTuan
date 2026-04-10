# 多人記帳分帳應用

一個完整的多人協作記帳應用，支持創建消費群組、記錄交易、自動分帳和結算。

## 📋 項目概述

**技術棧**
- **前端**: Vue 3 + TypeScript + Vite + Tailwind CSS
- **後端**: Python FastAPI + SQLAlchemy + PostgreSQL
- **數據庫**: PostgreSQL 13+
- **緩存**: Redis 6+
- **部署**: Docker + Docker Compose

**核心功能**
- ✅ 用戶認證（註冊/登錄）
- ✅ 群組管理（創建/編輯/刪除）
- ✅ 交易記錄（記錄消費）
- ✅ 智能分帳（多種分帳方式）
- ✅ 自動結算（計算欠款）
- ✅ 統計分析（消費報表）

## 🚀 快速開始

### 方式 1: Docker Compose（推薦）

```bash
# 啟動所有服務
docker-compose up -d

# 訪問應用
# 前端: http://localhost:5173
# 後端 API: http://localhost:8000
# API 文檔: http://localhost:8000/docs
```

### 方式 2: 本地開發

#### 後端設置

```bash
cd backend

# 創建虛擬環境
python -m venv venv
source venv/bin/activate  # Linux/Mac

# 安裝依賴
pip install -r requirements.txt

# 配置環境變量
cp .env.example .env

# 初始化數據庫
alembic upgrade head

# 運行開發服務器
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

#### 前端設置

```bash
cd frontend

# 安裝依賴
npm install

# 配置環境變量
cp .env.example .env

# 運行開發服務器
npm run dev
```

## 📁 項目結構

```
expense-sharing-app/
├── backend/                 # FastAPI 後端
│   ├── app/
│   │   ├── main.py         # 應用入口
│   │   ├── config.py       # 配置管理
│   │   ├── database.py     # 數據庫連接
│   │   ├── common/         # 通用組件
│   │   └── modules/        # 功能模塊
│   ├── migrations/         # 數據庫遷移
│   ├── requirements.txt    # 依賴管理
│   └── README.md
│
├── frontend/                # Vue 3 前端
│   ├── src/
│   │   ├── main.ts
│   │   ├── App.vue
│   │   ├── components/     # 可復用組件
│   │   ├── pages/          # 頁面
│   │   ├── stores/         # Pinia 狀態管理
│   │   ├── services/       # API 服務
│   │   ├── router/         # 路由配置
│   │   ├── types/          # TypeScript 類型
│   │   └── styles/         # 樣式
│   ├── index.html
│   ├── package.json
│   └── README.md
│
├── openspec/                # 規格文檔
│   ├── specs/              # 功能規格
│   └── changes/            # 提案文檔
│
└── docker-compose.yml      # Docker 編排
```

## 📚 API 文檔

### 認證端點

#### 用戶註冊
```
POST /api/v1/auth/register
Content-Type: application/json

{
  "username": "john_doe",
  "email": "john@example.com",
  "password": "secure_password",
  "display_name": "John Doe"
}

Response:
{
  "code": 200,
  "message": "註冊成功",
  "data": {
    "id": "uuid",
    "username": "john_doe",
    "email": "john@example.com",
    "display_name": "John Doe",
    "created_at": "2026-04-10T10:30:00Z"
  }
}
```

#### 用戶登錄
```
POST /api/v1/auth/login
Content-Type: application/json

{
  "username": "john_doe",
  "password": "secure_password"
}

Response:
{
  "code": 200,
  "message": "登錄成功",
  "data": {
    "access_token": "eyJ0eXAiOiJKV1QiLCJhbGc...",
    "token_type": "bearer",
    "user": {
      "id": "uuid",
      "username": "john_doe",
      "email": "john@example.com",
      "display_name": "John Doe"
    }
  }
}
```

## 🎯 開發指南

### 添加新的 API 端點

1. **創建 Schema (Pydantic 模型)**
   ```python
   # app/modules/example/schema.py
   from pydantic import BaseModel
   
   class ExampleRequest(BaseModel):
       name: str
   ```

2. **創建 Service (業務邏輯)**
   ```python
   # app/modules/example/service.py
   class ExampleService:
       def __init__(self, db: Session):
           self.db = db
   ```

3. **創建 Router (路由)**
   ```python
   # app/modules/example/router.py
   from fastapi import APIRouter
   
   router = APIRouter()
   
   @router.get("/")
   async def get_example():
       return {"message": "example"}
   ```

4. **在 main.py 註冊路由**
   ```python
   app.include_router(example_router, prefix="/api/v1/example")
   ```

### 添加新的前端頁面

1. **創建頁面組件**
   ```vue
   <!-- src/pages/example/ExamplePage.vue -->
   <template>
     <div>Example Page</div>
   </template>
   
   <script setup lang="ts">
   // 頁面邏輯
   </script>
   ```

2. **在路由中添加**
   ```typescript
   // src/router/index.ts
   {
     path: 'example',
     component: () => import('@/pages/example/ExamplePage.vue'),
     name: 'Example'
   }
   ```

## 🧪 測試

### 後端測試
```bash
cd backend

# 運行所有測試
pytest

# 運行特定測試
pytest tests/unit/test_auth.py

# 生成覆蓋率報告
pytest --cov=app tests/
```

### 前端測試
```bash
cd frontend

# 運行所有測試
npm run test

# 查看測試覆蓋率
npm run test:coverage
```

## 📦 部署

### 生產部署（使用 Docker）

```bash
# 構建鏡像
docker-compose -f docker-compose.yml build

# 運行生產環境
docker-compose -f docker-compose.yml up -d
```

### 環境變量配置

後端 (`.env`)
```
DATABASE_URL=postgresql://user:password@host/dbname
REDIS_URL=redis://host:6379
SECRET_KEY=your-secret-key-change-in-production
DEBUG=False
```

前端 (`.env`)
```
VITE_API_BASE_URL=https://api.example.com
```

## 🐛 常見問題

### 1. 數據庫連接失敗

確保 PostgreSQL 正在運行，並檢查連接字符串：
```bash
psql postgresql://expense_user:expense_password@localhost/expense_sharing
```

### 2. 前端無法連接到後端

檢查 CORS 配置和 API 基礎 URL 設置。

### 3. Port 被佔用

更改 `docker-compose.yml` 中的端口映射或停止佔用端口的進程。

## 📝 規格文檔

詳細的功能規格和架構設計文檔位於 `openspec/specs/` 目錄：

- `expense-sharing.md` - 完整功能規格
- `database-schema.sql` - 數據庫架構
- `technical-architecture.md` - 技術架構
- `vue3-frontend-guide.md` - 前端開發指南
- `python-fastapi-backend-guide.md` - 後端開發指南

## 📄 許可證

MIT License

## 👥 貢獻

歡迎提交 Issue 和 Pull Request！

## 📞 聯繫

如有任何問題或建議，請提交 Issue。

---

**開發中的功能**
- [ ] 用戶頭像上傳
- [ ] 郵件通知
- [ ] 支付集成
- [ ] 移動端應用
- [ ] 實時協作
- [ ] 高級分析報告
