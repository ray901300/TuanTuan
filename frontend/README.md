# 前端項目 - 多人記帳分帳應用

Vue 3 + TypeScript + Vite + Tailwind CSS

## 快速開始

### 1. 環境設置

```bash
# 進入前端目錄
cd frontend

# 安裝依賴
npm install
```

### 2. 配置環境變量

```bash
# 複製示例文件
cp .env.example .env

# 編輯 .env 文件，設置 API 基礎 URL
```

### 3. 運行開發服務器

```bash
npm run dev

# 訪問應用
# http://localhost:5173
```

## 項目結構

```
frontend/
├── src/
│   ├── main.ts              # 應用入口
│   ├── App.vue              # 根組件
│   ├── components/          # 可復用組件
│   ├── pages/               # 頁面組件
│   ├── stores/              # Pinia 狀態管理
│   ├── services/            # API 服務層
│   ├── router/              # 路由配置
│   ├── types/               # TypeScript 類型
│   ├── styles/              # 全局樣式
│   └── utils/               # 工具函數
├── public/                  # 靜態資源
├── index.html               # HTML 模板
├── vite.config.ts           # Vite 配置
├── tsconfig.json            # TypeScript 配置
├── tailwind.config.js       # Tailwind 配置
├── package.json             # 依賴管理
└── .env.example             # 環境變量示例
```

## 常用命令

```bash
# 開發服務器
npm run dev

# 構建生產版本
npm run build

# 預覽生產構建
npm run preview

# 代碼檢查和格式化
npm run lint

# 類型檢查
npm run type-check

# 運行測試
npm run test

# 運行測試（UI 模式）
npm run test:ui

# 測試覆蓋率
npm run test:coverage
```

## 技術棧

- **框架**: Vue 3
- **語言**: TypeScript
- **構建**: Vite
- **狀態管理**: Pinia
- **路由**: Vue Router 4
- **UI 組件**: Element Plus
- **樣式**: Tailwind CSS
- **HTTP**: Axios
- **圖表**: ECharts
- **測試**: Vitest + Vue Test Utils
- **工具**: ESLint + Prettier

## 功能頁面

### 認證
- [x] 登錄頁面
- [ ] 註冊頁面
- [ ] 忘記密碼

### 群組
- [ ] 群組列表
- [ ] 群組詳情
- [ ] 創建群組
- [ ] 群組設置
- [ ] 成員管理

### 交易
- [ ] 交易列表
- [ ] 新增交易
- [ ] 編輯交易
- [ ] 刪除交易
- [ ] 交易篩選

### 分帳
- [ ] 分帳編輯
- [ ] 分帳預覽
- [ ] 多種分帳方式

### 結算
- [ ] 結算頁面
- [ ] 結算歷史
- [ ] 結算詳情

### 統計
- [ ] 消費統計
- [ ] 分類分析
- [ ] 成員分析
- [ ] 圖表展示

## 開發指南

### 組件開發

```vue
<template>
  <div class="my-component">
    <button @click="handleClick">Click me</button>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'

const count = ref(0)

const handleClick = () => {
  count.value++
}
</script>

<style scoped>
.my-component {
  padding: 1rem;
}
</style>
```

### 狀態管理

使用 Pinia 進行狀態管理，定義在 `src/stores` 目錄中。

```typescript
import { defineStore } from 'pinia'
import { ref, computed } from 'vue'

export const useCounterStore = defineStore('counter', () => {
  const count = ref(0)
  
  const doubleCount = computed(() => count.value * 2)
  
  const increment = () => count.value++
  
  return { count, doubleCount, increment }
})
```

### API 調用

API 服務定義在 `src/services/api` 目錄中。

```typescript
import api from '@/services/client'

export async function getGroups() {
  const response = await api.get('/api/v1/groups')
  return response.data
}
```

## 貢獻

歡迎提交 Issue 和 Pull Request！

## 許可

MIT License
