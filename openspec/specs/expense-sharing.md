# 多人記帳分帳功能規格書

## 1. 項目概述

### 1.1 目標
建立一個多人協作的記帳分帳應用，支持用戶群組內的共同消費管理和智能分帳計算。

### 1.2 主要功能
- **用戶和群組管理**：支持多人群組、成員管理
- **交易記錄**：記錄群組內的消費明細
- **智能分帳**：自動計算各成員間的應付應收金額
- **結算功能**：生成結算單、支持多種分帳方式
- **統計報表**：消費分類、人均消費等分析

---

## 2. 核心概念

### 2.1 用戶 (User)
- 唯一標識、姓名、郵箱、頭像
- 帳戶餘額跟蹤

### 2.2 群組 (Group)
- 多人消費群組（如室友、朋友聚餐等）
- 成員管理、邀請機制

### 2.3 交易 (Transaction)
- 記錄誰在什麼時間花了多少錢
- 支持分帳參與者設置

### 2.4 分帳 (Split)
- 支持多種分帳方式：
  - **等額分帳** (Equal)：均分
  - **按比例分帳** (Percentage)：按百分比
  - **按金額分帳** (Amount)：指定具體金額
  - **自定分帳** (Custom)：複雜分帳方式

### 2.5 結算 (Settlement)
- 計算群組內各成員的應付應收
- 簡化結算路徑，減少轉帳次數

---

## 3. 數據模型

### 3.1 User (用戶表)
```
id                  UUID PRIMARY KEY
username            VARCHAR(100) UNIQUE NOT NULL
email               VARCHAR(100) UNIQUE NOT NULL
password_hash       VARCHAR(255) NOT NULL
display_name        VARCHAR(100)
avatar_url          VARCHAR(255)
created_at          TIMESTAMP DEFAULT NOW()
updated_at          TIMESTAMP DEFAULT NOW()
```

### 3.2 Group (群組表)
```
id                  UUID PRIMARY KEY
name                VARCHAR(100) NOT NULL
description         TEXT
owner_id            UUID FOREIGN KEY (users.id)
currency            VARCHAR(3) DEFAULT 'CNY'
created_at          TIMESTAMP DEFAULT NOW()
updated_at          TIMESTAMP DEFAULT NOW()
```

### 3.3 GroupMember (群組成員表)
```
id                  UUID PRIMARY KEY
group_id            UUID FOREIGN KEY (groups.id)
user_id             UUID FOREIGN KEY (users.id)
joined_at           TIMESTAMP DEFAULT NOW()
role                ENUM ('admin', 'member')
UNIQUE(group_id, user_id)
```

### 3.4 Transaction (交易表)
```
id                  UUID PRIMARY KEY
group_id            UUID FOREIGN KEY (groups.id)
paid_by_id          UUID FOREIGN KEY (users.id)  # 誰付的錢
description         VARCHAR(200) NOT NULL
amount              DECIMAL(10, 2) NOT NULL
category            VARCHAR(50)  # 分類：食物、交通、住宿等
split_type          ENUM ('equal', 'percentage', 'amount', 'custom')
created_at          TIMESTAMP DEFAULT NOW()
created_by_id       UUID FOREIGN KEY (users.id)
transaction_date    DATE NOT NULL
```

### 3.5 Split (分帳明細表)
```
id                  UUID PRIMARY KEY
transaction_id      UUID FOREIGN KEY (transactions.id)
user_id             UUID FOREIGN KEY (users.id)  # 應付者
amount              DECIMAL(10, 2) NOT NULL  # 該人應付的金額
percentage          DECIMAL(5, 2)  # 如果是百分比分帳
notes               TEXT
```

### 3.6 Settlement (結算表)
```
id                  UUID PRIMARY KEY
group_id            UUID FOREIGN KEY (groups.id)
debtor_id           UUID FOREIGN KEY (users.id)   # 欠債者
creditor_id         UUID FOREIGN KEY (users.id)   # 債權者
amount              DECIMAL(10, 2) NOT NULL
status              ENUM ('pending', 'settled', 'cancelled')
created_at          TIMESTAMP DEFAULT NOW()
settled_at          TIMESTAMP
settlement_date     DATE
```

---

## 4. API 設計

### 4.1 用戶接口
```
POST   /api/v1/auth/register          # 註冊
POST   /api/v1/auth/login             # 登錄
GET    /api/v1/users/profile          # 獲取個人資料
PUT    /api/v1/users/profile          # 更新個人資料
```

### 4.2 群組接口
```
POST   /api/v1/groups                 # 創建群組
GET    /api/v1/groups                 # 獲取用戶的所有群組
GET    /api/v1/groups/:id             # 獲取群組詳情
PUT    /api/v1/groups/:id             # 更新群組
DELETE /api/v1/groups/:id             # 刪除群組

POST   /api/v1/groups/:id/members     # 邀請成員
GET    /api/v1/groups/:id/members     # 獲取群組成員
DELETE /api/v1/groups/:id/members/:userId  # 移除成員
```

### 4.3 交易接口
```
POST   /api/v1/groups/:id/transactions        # 創建交易
GET    /api/v1/groups/:id/transactions        # 獲取群組交易列表
GET    /api/v1/groups/:id/transactions/:txId  # 獲取交易詳情
PUT    /api/v1/groups/:id/transactions/:txId  # 編輯交易
DELETE /api/v1/groups/:id/transactions/:txId  # 刪除交易
```

### 4.4 分帳結算接口
```
GET    /api/v1/groups/:id/balance             # 獲取群組結算詳情
GET    /api/v1/groups/:id/balances/:userId    # 獲取用戶欠債清單

POST   /api/v1/groups/:id/settlements         # 記錄結算
GET    /api/v1/groups/:id/settlements         # 獲取結算歷史
PUT    /api/v1/groups/:id/settlements/:id     # 更新結算狀態
```

### 4.5 統計接口
```
GET    /api/v1/groups/:id/stats/summary       # 群組統計摘要
GET    /api/v1/groups/:id/stats/categories    # 分類統計
GET    /api/v1/groups/:id/stats/members       # 成員統計
```

---

## 5. 核心業務邏輯

### 5.1 交易流程
1. 用戶A在群組中記錄一筆消費（例如：聚餐費用 ¥300）
2. 選擇分帳方式和參與者（例：A、B、C 三人等額分帳）
3. 系統自動計算每人應付：300 ÷ 3 = ¥100/人
4. A 已付 ¥300，應付 ¥100，所以 B、C 各欠 A ¥100

### 5.2 結算算法
根據交易記錄計算每對用戶間的淨債務：
1. 匯總所有交易，計算每人的欠款和應收
2. 合併同方向的債務（簡化結算）
3. 生成最簡結算方案（減少轉帳次數）

### 5.3 支持的分帳方式
| 方式 | 描述 | 使用場景 |
|------|------|--------|
| Equal | 均分 | 餐廳合餐、房租平分 |
| Percentage | 按比例 | 不同消費能力 |
| Amount | 指定金額 | 某人只消費部分 |
| Custom | 自定義 | 複雜分帳情況 |

---

## 6. 前端設計

### 6.1 主要頁面
1. **登錄/註冊頁面** - 用戶認證
2. **群組列表頁面** - 查看所有群組
3. **群組詳情頁面** - 成員、交易、結算情況
4. **新增交易頁面** - 記錄消費
5. **分帳設置頁面** - 配置分帳方式
6. **結算頁面** - 查看和管理結算
7. **統計分析頁面** - 消費報表和圖表

### 6.2 主要功能組件
- 群組卡片組件
- 交易列表組件
- 分帳編輯器組件
- 結算計算器組件
- 圖表和統計組件

---

## 7. 技術棧

### 7.1 推薦方案
**前端**
- Vue.js 3
- TypeScript
- Tailwind CSS + Element Plus
- Axios
- Pinia (狀態管理)
- Vite (構建工具)
- Vue Router (路由)

**後端**
- Python 3.10+
- FastAPI (Web 框架)
- PostgreSQL
- SQLAlchemy (ORM)
- Pydantic (數據驗證)
- JWT 認證
- Redis (緩存)
- Alembic (數據庫遷移)

**部署**
- Docker 容器化
- Docker Compose 本地開發
- CI/CD 流程

---

## 8. 開發階段

### Phase 1: MVP (最小可行產品)
- [x] 用戶認證系統
- [x] 群組創建和成員管理
- [x] 基礎交易記錄
- [x] 等額分帳
- [x] 基礎結算計算

### Phase 2: 功能擴展
- [ ] 多種分帳方式
- [ ] 交易編輯和刪除
- [ ] 結算歷史追蹤
- [ ] 分類統計

### Phase 3: 優化
- [ ] 高級報表分析
- [ ] 移動端適配
- [ ] 導出功能（PDF/Excel）
- [ ] 通知提醒

---

## 9. 安全考慮

- 密碼加密存儲
- JWT Token 認證和授權
- 輸入驗證和 SQL 注入防護
- HTTPS/TLS 加密傳輸
- 速率限制 (Rate Limiting)
- 數據備份和恢復機制

---

## 10. 交易示例

### 場景：室友三人共同生活
```
交易1：小明在超市買菜 ¥300（A、B、C 三人用）
- 小明已付 ¥300
- 小王應付 ¥100
- 小李應付 ¥100

交易2：小王支付水電費 ¥90（A、B、C 三人分攤）
- 小王已付 ¥90
- 小明應付 ¥30
- 小李應付 ¥30

結算結果：
- 小王 欠 小明 ¥70（100 - 30）
- 小李 欠 小明 ¥70（100 - 30）
```

---

## 更新日誌
- **2026-04-10**: 初始版本，包含完整的功能規格和數據模型
