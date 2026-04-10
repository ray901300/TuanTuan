# 多人記帳分帳應用 - 技術架構文檔

## 目錄
1. [系統架構](#系統架構)
2. [前端架構](#前端架構)
3. [後端架構](#後端架構)
4. [數據庫架構](#數據庫架構)
5. [部署架構](#部署架構)
6. [API 規範](#api-規範)
7. [核心算法](#核心算法)

---

## 系統架構

### 整體架構圖
```
┌─────────────────────────────────────────────────────────────┐
│                        前端層 (React)                          │
│  ┌──────────────────────────────────────────────────────────┤
│  │ 用戶界面層 | 路由層 | 狀態管理層 | API 客戶端           │
│  └──────────────────────────────────────────────────────────┘
└─────────────────────────────────────────────────────────────┘
                              ↓
            HTTP/HTTPS + JSON API (REST)
                              ↓
┌─────────────────────────────────────────────────────────────┐
│                    API 網關層 (API Gateway)                    │
│  ┌──────────────────────────────────────────────────────────┤
│  │ 認證 (JWT) | 速率限制 | 日誌 | 監控                      │
│  └──────────────────────────────────────────────────────────┘
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│                   應用服務層 (Node.js/Express)                │
│  ┌──────────────────────────────────────────────────────────┤
│  │ 路由控制器 | 業務邏輯 | 驗證層 | 中間件                 │
│  │  - 用戶服務 | 群組服務 | 交易服務 | 分帳服務            │
│  └──────────────────────────────────────────────────────────┘
└─────────────────────────────────────────────────────────────┘
                              ↓
      ┌─────────────────────┬─────────────────┐
      ↓                     ↓                 ↓
┌────────────┐      ┌────────────┐    ┌──────────┐
│ PostgreSQL │      │  Redis     │    │   S3     │
│ 主數據庫   │      │  緩存層    │    │ 文件存儲 │
└────────────┘      └────────────┘    └──────────┘
```

### 核心模塊划分
```
expense-sharing-app/
├── frontend/                          # 前端應用
│   ├── src/
│   │   ├── components/               # 可復用組件
│   │   ├── pages/                    # 頁面
│   │   ├── services/                 # API 客戶端
│   │   ├── store/                    # Redux 狀態管理
│   │   ├── hooks/                    # 自定義 Hooks
│   │   ├── utils/                    # 工具函數
│   │   └── types/                    # TypeScript 類型
│   └── package.json
│
├── backend/                           # 後端應用
│   ├── src/
│   │   ├── modules/                  # 功能模塊
│   │   │   ├── auth/                 # 認證模塊
│   │   │   ├── users/                # 用戶模塊
│   │   │   ├── groups/               # 群組模塊
│   │   │   ├── transactions/         # 交易模塊
│   │   │   ├── splits/               # 分帳模塊
│   │   │   └── settlements/          # 結算模塊
│   │   ├── common/                   # 通用組件
│   │   │   ├── middleware/           # 中間件
│   │   │   ├── guards/               # 守衛
│   │   │   ├── filters/              # 異常過濾
│   │   │   └── decorators/           # 裝飾器
│   │   ├── database/                 # 數據庫配置
│   │   ├── config/                   # 配置管理
│   │   └── main.ts                   # 應用入口
│   ├── test/                         # 測試文件
│   └── package.json
│
├── docker-compose.yml                # 容器編排
├── .env.example                      # 環境變量示例
└── README.md
```

---

## 前端架構

### 技術棧
| 技術 | 版本 | 用途 |
|------|------|------|
| Vue.js | 3+ | 前端框架 |
| TypeScript | 5+ | 類型安全 |
| Vue Router | 4+ | 路由管理 |
| Pinia | 2+ | 狀態管理 |
| Tailwind CSS | 3+ | 樣式框架 |
| Element Plus | 2+ | UI 組件庫 |
| Axios | 1.4+ | HTTP 客戶端 |
| VueQuery | 5+ | 數據獲取和同步 |
| ECharts | 5+ | 圖表庫 |
| Vite | 4+ | 構建工具 |

### 頁面結構
```
HOME (/)
├── 認證頁面
│   ├── /auth/login           - 登錄頁
│   └── /auth/register        - 註冊頁
│
├── 主應用 (/app)
│   ├── /app/groups           - 群組列表
│   ├── /app/groups/:id       - 群組詳情
│   │   ├── /transactions     - 交易列表
│   │   ├── /settlements      - 結算頁面
│   │   └── /statistics       - 統計分析
│   ├── /app/create-group     - 創建群組
│   └── /app/profile          - 個人資料
```

### 狀態管理結構
```
Pinia Store
├── auth                     # 認證狀態
│   ├── user               # 當前用戶信息
│   └── token              # 認證令牌
│
├── groups                   # 群組狀態
│   ├── list               # 群組列表
│   ├── current            # 當前選中群組
│   └── members            # 群組成員
│
├── transactions             # 交易狀態
│   ├── list               # 交易列表
│   ├── filter             # 篩選條件
│   └── current            # 當前編輯的交易
│
├── settlements              # 結算狀態
│   ├── balances           # 餘額統計
│   └── history            # 結算歷史
│
└── ui                       # UI 狀態
    ├── loading            # 加載狀態
    ├── error              # 錯誤信息
    └── modals             # 對話框狀態
```

### 組件層次結構
```
<App>
├── <Router>
│   ├── <AuthLayout>
│   │   ├── <LoginPage>
│   │   └── <RegisterPage>
│   │
│   └── <AppLayout>
│       ├── <Sidebar>
│       ├── <Navbar>
│       └── <MainContent>
│           ├── <GroupsPage>
│           │   └── <GroupCard>
│           │
│           ├── <GroupDetailPage>
│           │   ├── <TransactionList>
│           │   │   └── <TransactionItem>
│           │   ├── <SettlementPanel>
│           │   └── <StatisticsChart>
│           │
│           └── <ProfilePage>
```

### API 客戶端層
```typescript
// 服務分層結構
/src/services
├── api/
│   ├── auth.ts          # 認證 API
│   ├── users.ts         # 用戶 API
│   ├── groups.ts        # 群組 API
│   ├── transactions.ts  # 交易 API
│   ├── settlements.ts   # 結算 API
│   └── statistics.ts    # 統計 API
│
└── client.ts            # Axios 實例配置
```

---

## 後端架構

### 技術棧
| 技術 | 版本 | 用途 |
|------|------|------|
| Python | 3.10+ | 運行時 |
| FastAPI | 0.100+ | Web 框架 |
| SQLAlchemy | 2+ | ORM 框架 |
| Pydantic | 2+ | 數據驗證 |
| PostgreSQL | 13+ | 主數據庫 |
| Redis | 6+ | 緩存和會話 |
| PyJWT | 2+ | JWT 認證 |
| passlib | 1.7+ | 密碼加密 |
| python-dotenv | 1+ | 環境變量管理 |
| uvicorn | 0.20+ | ASGI 伺服器 |
| Alembic | 1.10+ | 數據庫遷移 |
| loguru | 0.7+ | 日誌記錄 |

### 核心模塊設計

#### 1. 認證模塊 (auth)
```python
/src/modules/auth/
├── router.py           # API 路由
├── service.py          # 業務邏輯
├── schema.py           # Pydantic 模型
├── models.py           # 數據庫模型
└── security.py         # JWT 和密碼工具
```

功能：
- 用戶註冊、登錄、登出
- JWT Token 管理
- 密碼加密和驗證

#### 2. 用戶模塊 (users)
```python
/src/modules/users/
├── router.py
├── service.py
├── schema.py
└── models.py
```

功能：
- 用戶信息管理
- 個人資料更新
- 用戶查詢

#### 3. 群組模塊 (groups)
```python
/src/modules/groups/
├── router.py
├── service.py
├── members_service.py
├── schema.py
└── models.py
```

功能：
- 群組 CRUD
- 成員管理（添加、移除、角色管理）
- 群組邀請

#### 4. 交易模塊 (transactions)
```python
/src/modules/transactions/
├── router.py
├── service.py
├── schema.py
└── models.py
```

功能：
- 交易創建、編輯、刪除
- 交易列表和查詢
- 分類管理

#### 5. 分帳模塊 (splits)
```python
/src/modules/splits/
├── router.py
├── service.py
├── schema.py
├── models.py
└── strategies/
    ├── equal_split.py         # 等額分帳
    ├── percentage_split.py    # 百分比分帳
    ├── amount_split.py        # 金額分帳
    └── custom_split.py        # 自定分帳
```

功能：
- 分帳規則定義
- 分帳明細創建
- 分帳計算驗證

#### 6. 結算模塊 (settlements)
```python
/src/modules/settlements/
├── router.py
├── service.py
├── calculator.py          # 結算計算引擎
├── schema.py
└── models.py
```

功能：
- 結算計算（智能算法）
- 結算記錄管理
- 結算摘要統計

### 項目結構
```python
expense-sharing-app/
├── backend/
│   ├── app/
│   │   ├── main.py                 # 應用入口
│   │   ├── config.py               # 配置管理
│   │   ├── database.py             # 數據庫連接
│   │   ├── dependencies.py         # 依賴注入
│   │   │
│   │   ├── modules/                # 功能模塊
│   │   │   ├── auth/
│   │   │   ├── users/
│   │   │   ├── groups/
│   │   │   ├── transactions/
│   │   │   ├── splits/
│   │   │   └── settlements/
│   │   │
│   │   ├── common/                 # 通用組件
│   │   │   ├── middleware.py       # 中間件
│   │   │   ├── security.py         # 安全工具
│   │   │   ├── exception.py        # 異常定義
│   │   │   └── schemas.py          # 通用 Schema
│   │   │
│   │   └── models/                 # 數據庫模型
│   │       └── base.py             # 基類
│   │
│   ├── migrations/                 # Alembic 遷移
│   ├── tests/                      # 測試文件
│   ├── requirements.txt            # Python 依賴
│   ├── .env.example                # 環境變量示例
│   └── README.md
```

### 中間件和依賴注入
```python
/src/common
├── middleware.py
│   ├── auth_middleware      # 認證中間件
│   ├── logging_middleware   # 日誌中間件
│   └── error_handler        # 異常處理
│
└── dependencies.py
    ├── get_db              # 數據庫會話
    ├── get_current_user    # 獲取當前用戶
    └── validate_group_access  # 群組訪問驗證
```

---

## 數據庫架構

### ER 圖簡化版
```
User (用戶)
  ├── 1:N → Group (擁有的群組)
  ├── N:M → Group (通過 GroupMember 參與)
  ├── 1:N → Transaction (創建的交易)
  ├── 1:N → Settlement (作為債務人或債權人)
  └── 1:N → AuditLog (操作記錄)

Group (群組)
  ├── 1:N → GroupMember
  ├── 1:N → Transaction
  ├── 1:N → Settlement
  └── 1:N → MemberBalance

GroupMember (群組成員)
  ├── N:1 → User
  └── N:1 → Group

Transaction (交易)
  ├── N:1 → Group
  ├── N:1 → User (paid_by)
  ├── N:1 → User (created_by)
  └── 1:N → Split

Split (分帳)
  ├── N:1 → Transaction
  └── N:1 → User

Settlement (結算)
  ├── N:1 → Group
  ├── N:1 → User (debtor)
  └── N:1 → User (creditor)

MemberBalance (餘額緩存)
  ├── N:1 → Group
  └── N:1 → User
```

### 索引策略
| 表名 | 索引 | 目的 |
|------|------|------|
| users | username, email | 快速查找用戶 |
| groups | owner_id, created_at | 用戶群組列表 |
| group_members | (group_id, user_id), user_id | 成員查詢 |
| transactions | (group_id, date), paid_by_id | 交易查詢 |
| splits | (transaction_id, user_id) | 分帳查詢 |
| settlements | (group_id, status), (debtor, creditor) | 結算查詢 |

### 分區策略（大數據量時）
- 交易表按 transaction_date 按月分區
- 結算表按 created_at 按月分區
- 審計日誌按月分區

---

## 部署架構

### Docker 容器化
```yaml
# docker-compose.yml 結構
services:
  postgres:          # PostgreSQL 數據庫
  redis:             # Redis 緩存
  backend:           # Node.js 應用
  frontend:          # React 應用（Nginx）
  
volumes:
  postgres_data:     # 數據庫持久化
  redis_data:        # Redis 持久化
```

### CI/CD 流程
```
Git Push
  ↓
GitHub Actions
  ├── Lint 檢查
  ├── 單元測試
  ├── 集成測試
  ├── 構建 Docker 鏡像
  └── 推送到鏡像倉庫
  ↓
自動部署
  ├── 拉取最新鏡像
  ├── 運行數據庫遷移
  ├── 重啟容器
  └── 健康檢查
```

### 部署環境
| 環境 | 用途 | 配置 |
|------|------|------|
| 開發 | 本地開發 | docker-compose.yml |
| 測試 | 功能測試 | 簡化配置 |
| 預發布 | 灰度發布 | 完整配置 |
| 生產 | 用戶生產 | 高可用配置 |

---

## API 規範

### 請求格式
```http
GET /api/v1/groups
Authorization: Bearer {token}
Content-Type: application/json
```

### 響應格式
```json
{
  "code": 200,
  "message": "success",
  "data": {
    // 響應數據
  },
  "timestamp": "2026-04-10T10:30:00Z"
}
```

### 錯誤格式
```json
{
  "code": 400,
  "message": "Invalid input",
  "errors": [
    {
      "field": "amount",
      "message": "Amount must be positive"
    }
  ],
  "timestamp": "2026-04-10T10:30:00Z"
}
```

### 分頁格式
```json
{
  "code": 200,
  "data": {
    "items": [...],
    "pagination": {
      "page": 1,
      "pageSize": 20,
      "total": 100,
      "totalPages": 5
    }
  }
}
```

---

## 核心算法

### 1. 等額分帳算法
```typescript
function splitEqual(totalAmount: number, participants: number): number[] {
    const baseAmount = Math.floor(totalAmount * 100) / 100;
    const perPerson = baseAmount / participants;
    return new Array(participants).fill(perPerson);
}
```

### 2. 結算簡化算法
```typescript
/**
 * 將複雜的債務關係簡化為最少的轉帳次數
 * 輸入：所有交易和分帳記錄
 * 輸出：最優結算方案
 */
function simplifySettlements(balances: Map<string, number>): Settlement[] {
    // 1. 分離正債務和負債務
    const debtors = [];   // 欠錢的人
    const creditors = []; // 被欠的人
    
    // 2. 排序（從大到小）
    // 3. 貪心匹配：最大債務人 vs 最大債權人
    // 4. 返回簡化後的結算清單
}
```

### 3. 交易驗證算法
```typescript
/**
 * 驗證交易中的所有分帳和是否正確
 */
function validateTransactionSplits(
    transaction: Transaction,
    splits: Split[]
): boolean {
    const totalSplit = splits.reduce((sum, split) => sum + split.amount, 0);
    return Math.abs(totalSplit - transaction.amount) < 0.01; // 允許 0.01 的浮點誤差
}
```

---

## 性能優化策略

### 1. 數據庫優化
- 適當的索引和複合索引
- 查詢結果分頁
- 視圖和存儲過程
- 連接池

### 2. 緩存策略
- Redis 緩存用戶信息
- 緩存群組成員列表
- 緩存結算摘要數據
- 設置合理的過期時間

### 3. 異步處理
- 非關鍵操作異步化
- 審計日誌異步記錄
- 郵件通知異步發送

### 4. 前端優化
- 代碼分割
- 懶加載
- 請求合併
- 本地緩存

---

## 監控和日誌

### 日誌級別
- **ERROR**：系統錯誤，需要立即處理
- **WARN**：警告信息，可能需要關注
- **INFO**：重要信息，記錄業務流程
- **DEBUG**：調試信息，用於開發

### 監控指標
- API 響應時間
- 錯誤率
- 數據庫查詢耗時
- 系統資源使用率

---

## 安全考慮

1. **認證**：JWT Token，設置合理的過期時間
2. **授權**：基於角色的訪問控制 (RBAC)
3. **數據驗證**：前後端都進行驗證
4. **加密**：HTTPS 傳輸，密碼 Hash 存儲
5. **防護**：SQL 注入、XSS、CSRF、速率限制

---

## 更新日誌

- **2026-04-10**：初始版本，完整的技術架構文檔
