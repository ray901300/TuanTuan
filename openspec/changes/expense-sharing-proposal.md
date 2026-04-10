# 功能提案 - 多人記帳分帳應用

## 提案編號
`FEATURE-2026-04-10-001`

## 提案日期
2026-04-10

## 功能名稱
多人記帳分帳系統 (Multi-User Expense Sharing System)

## 功能描述
一個完整的多人協作記帳應用，支持用戶創建消費群組、記錄交易、自動計算分帳、生成結算單。適用於室友、朋友聚餐、團體旅遊等多人共享消費場景。

## 業務價值
- **用戶粘性**：群組功能提高用戶留存
- **應用特色**：智能分帳計算是核心競爭力
- **市場需求**：舍友、朋友群組的強需求場景
- **貨幣化機會**：未來可開發高級功能（報表導出、數據分析）

## 目標用戶
- 舍友（2-6人）
- 朋友聚餐/聚會組織者（3-10人）
- 團體旅遊參與者
- 辦公室內部費用分攤（報銷等）

## 核心功能模塊

### 1. 用戶系統
- 用戶註冊/登錄
- 個人資料管理
- 頭像上傳

### 2. 群組管理
- 創建群組
- 邀請成員（通過邀請碼/郵箱）
- 移除成員
- 群組設置（名稱、貨幣單位等）

### 3. 交易管理
- 記錄交易（金額、描述、日期、分類）
- 編輯/刪除交易
- 交易分類
- 交易搜索/篩選

### 4. 分帳系統
- 多種分帳方式：
  - 等額分帳（最常用）
  - 按百分比分帳
  - 自定義金額分帳
  - 自定分帳（複雜場景）
- 靈活的參與者選擇
- 分帳預覽

### 5. 結算系統
- 自動計算群組成員間的債務關係
- 生成結算清單（誰欠誰多少錢）
- 結算歷史記錄
- 標記結算完成

### 6. 統計分析
- 群組消費統計
- 人均消費統計
- 分類消費統計
- 個人貢獻度統計
- 圖表展示

## 技術架構

### 前端
- **框架**：Vue.js 3 + TypeScript
- **UI庫**：Tailwind CSS + Element Plus
- **狀態管理**：Pinia
- **HTTP客戶端**：Axios
- **路由**：Vue Router v4
- **圖表**：ECharts / Chart.js
- **構建工具**：Vite

### 後端
- **框架**：FastAPI + Python 3.10+
- **ORM**：SQLAlchemy 2.0
- **數據庫**：PostgreSQL + Alembic 遷移
- **認證**：JWT + passlib
- **緩存**：Redis
- **ASGI伺服器**：Uvicorn
- **API文檔**：Swagger/OpenAPI (自動生成)

### 基礎設施
- **容器化**：Docker + Docker Compose
- **版本控制**：Git + GitHub
- **CI/CD**：GitHub Actions
- **監控**：Sentry (前端)/PM2 (後端)

## 開發計劃

### Phase 1: MVP (第1-4周)
**時間線**：2026年4月-5月

#### 後端
- [ ] 項目初始化和數據庫設計
- [ ] 用戶認證系統（註冊/登錄）
- [ ] 群組管理 API
- [ ] 交易管理 API（基礎）
- [ ] 等額分帳邏輯
- [ ] 結算計算邏輯
- [ ] 單元測試

#### 前端
- [ ] 項目初始化和設計系統
- [ ] 登錄/註冊頁面
- [ ] 群組列表頁面
- [ ] 群組詳情頁面
- [ ] 新增交易頁面（簡版）
- [ ] 結算頁面

#### 部署
- [ ] Docker 配置
- [ ] GitHub Actions CI/CD
- [ ] 測試環境部署

### Phase 2: 功能完善 (第5-8周)
**時間線**：2026年5月-6月

- [ ] 多種分帳方式支持
- [ ] 高級交易管理（編輯、刪除、篩選）
- [ ] 統計報表功能
- [ ] 交易分類系統
- [ ] 批量操作功能
- [ ] 數據校驗增強
- [ ] 集成測試

### Phase 3: 優化和發布 (第9-12周)
**時間線**：2026年6月-7月

- [ ] 性能優化
- [ ] UI/UX 改進
- [ ] 移動端適配優化
- [ ] 支持國際化 (i18n)
- [ ] 用戶反饋收集
- [ ] 安全審計
- [ ] 生產環境準備
- [ ] 公測發布

## 數據庫設計概覽

### 核心表結構
```
Users
├── Groups
│   ├── GroupMembers
│   ├── Transactions
│   │   └── Splits
│   └── Settlements
└── Preferences
```

**表數量**：7-10個核心表

## API 端點規劃

### 認證相關
- `POST /api/v1/auth/register`
- `POST /api/v1/auth/login`
- `POST /api/v1/auth/logout`
- `POST /api/v1/auth/refresh-token`

### 用戶相關
- `GET /api/v1/users/profile`
- `PUT /api/v1/users/profile`
- `PUT /api/v1/users/password`

### 群組相關（~15個端點）
- `POST /api/v1/groups` - 創建
- `GET /api/v1/groups` - 列表
- `GET /api/v1/groups/:id` - 詳情
- `PUT /api/v1/groups/:id` - 更新
- `DELETE /api/v1/groups/:id` - 刪除
- `POST /api/v1/groups/:id/members` - 邀請
- `GET /api/v1/groups/:id/members` - 成員列表
- `DELETE /api/v1/groups/:id/members/:userId` - 移除成員

### 交易相關（~8個端點）
- `POST /api/v1/groups/:id/transactions` - 創建
- `GET /api/v1/groups/:id/transactions` - 列表
- `GET /api/v1/groups/:id/transactions/:txId` - 詳情
- `PUT /api/v1/groups/:id/transactions/:txId` - 編輯
- `DELETE /api/v1/groups/:id/transactions/:txId` - 刪除

### 結算相關（~5個端點）
- `GET /api/v1/groups/:id/balance` - 結算詳情
- `GET /api/v1/groups/:id/settlements` - 結算歷史
- `POST /api/v1/groups/:id/settlements` - 記錄結算
- `PUT /api/v1/groups/:id/settlements/:id` - 更新狀態

### 統計相關（~4個端點）
- `GET /api/v1/groups/:id/stats/summary` - 摘要
- `GET /api/v1/groups/:id/stats/categories` - 分類
- `GET /api/v1/groups/:id/stats/members` - 成員統計

**API 總數**：~35個端點

## 風險評估

### 高風險
- **數據精度**：分帳計算的正確性是核心，需要充分測試
  - 缓解：單元測試 + 集成測試覆蓋所有分帳場景
- **浮點數精度**：金額計算涉及浮點數
  - 缓解：使用 Decimal 類型，避免浮點運算

### 中風險
- **並發修改**：多用戶同時編輯交易
  - 缓解：樂觀鎖 + 數據庫事務
- **性能**：大量交易的統計計算
  - 缓解：緩存 + 數據庫索引 + 異步計算

### 低風險
- **用戶體驗**：複雜的分帳邏輯可能讓用戶困惑
  - 缓解：優化 UI/UX，提供詳細説明文檔

## 成功指標

### 功能層面
- 所有 API 端點正常運作，測試覆蓋 >80%
- 支持至少 4 種分帳方式
- 分帳計算精度 100%

### 性能層面
- API 響應時間 <500ms
- 支持 100+ 人群組，1000+ 交易
- 前端首屏加載 <3s

### 用戶層面
- 新用戶 5 分鐘內完成首筆交易
- UI 評分 >4.5/5
- 核心功能無 bug

## 依賴和前置條件

- Node.js 18+
- PostgreSQL 13+
- Redis 6+
- Docker & Docker Compose

## 相關文檔

- 詳細功能規格：`specs/expense-sharing.md`
- API 文檔：待完成
- 數據庫設計：待完成
- UI 原型：待完成

## 贊同人

- 功能提案者：AI Assistant
- 提案日期：2026-04-10

---

**備註**：本提案包含完整的功能規劃，建議在開發前進行團隊評審和優先級排序。
