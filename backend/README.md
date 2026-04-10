# 後端項目 - 多人記帳分帳應用

Python FastAPI + SQLAlchemy + PostgreSQL

## 快速開始

### 1. 環境設置

```bash
# 進入後端目錄
cd backend

# 創建虛擬環境
python -m venv venv
source venv/bin/activate  # Linux/Mac
# 或
venv\Scripts\activate     # Windows

# 安裝依賴
pip install -r requirements.txt
```

### 2. 配置環境變量

```bash
# 複製示例文件
cp .env.example .env

# 編輯 .env 文件，設置數據庫連接等配置
# 默認使用本地 PostgreSQL，需要事先創建數據庫
```

### 3. 初始化數據庫

```bash
# 創建數據庫
createdb expense_sharing

# 執行數據庫遷移
alembic upgrade head
```

### 4. 運行開發服務器

```bash
# 運行 FastAPI 開發服務器
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# 訪問 API 文檔
# Swagger UI: http://localhost:8000/docs
# ReDoc: http://localhost:8000/redoc
```

## 項目結構

```
backend/
├── app/
│   ├── main.py              # 應用入口
│   ├── config.py            # 配置管理
│   ├── database.py          # 數據庫連接
│   ├── common/              # 通用組件
│   │   ├── response.py      # 響應格式
│   │   ├── security.py      # 安全工具
│   │   ├── exception.py     # 異常定義
│   │   └── logger.py        # 日誌配置
│   └── modules/             # 功能模塊
│       ├── auth/            # 認證模塊
│       ├── users/           # 用戶模塊
│       ├── groups/          # 群組模塊
│       ├── transactions/    # 交易模塊
│       ├── splits/          # 分帳模塊
│       └── settlements/     # 結算模塊
├── migrations/              # 數據庫遷移
├── tests/                   # 測試文件
├── requirements.txt         # Python 依賴
└── .env.example             # 環境變量示例
```

## API 端點

### 認證
- `POST /api/v1/auth/register` - 用戶註冊
- `POST /api/v1/auth/login` - 用戶登錄

### 用戶
- `GET /api/v1/users/profile` - 獲取個人資料
- `PUT /api/v1/users/profile` - 更新個人資料

### 群組
- `POST /api/v1/groups` - 創建群組
- `GET /api/v1/groups` - 獲取群組列表
- `GET /api/v1/groups/{id}` - 獲取群組詳情
- `PUT /api/v1/groups/{id}` - 更新群組
- `DELETE /api/v1/groups/{id}` - 刪除群組

## 常用命令

```bash
# 代碼格式化
black app

# 代碼檢查
flake8 app
isort app

# 運行測試
pytest

# 運行特定測試
pytest tests/unit/test_auth.py

# 生成數據庫遷移
alembic revision --autogenerate -m "Add new table"

# 執行遷移
alembic upgrade head

# 回滾遷移
alembic downgrade -1
```

## 技術棧

- **框架**: FastAPI 0.104+
- **ORM**: SQLAlchemy 2.0+
- **驗證**: Pydantic 2.0+
- **數據庫**: PostgreSQL 13+
- **認證**: JWT + passlib
- **服務器**: Uvicorn
- **日誌**: loguru

## 開發中的功能

- [x] 用戶認證系統（註冊/登錄）
- [x] 基本項目結構
- [ ] 群組管理
- [ ] 交易記錄
- [ ] 分帳計算
- [ ] 結算系統
- [ ] 統計分析
- [ ] 單元測試
- [ ] 集成測試

## 貢獻

歡迎提交 Issue 和 Pull Request！

## 許可

MIT License
