# Vue 3 前端架構指南

## 目錄
1. [項目結構](#項目結構)
2. [技術棧](#技術棧)
3. [核心概念](#核心概念)
4. [開發規範](#開發規範)

---

## 項目結構

```
frontend/
├── src/
│   ├── main.ts                          # 應用入口
│   ├── App.vue                          # 根組件
│   │
│   ├── components/                      # 可復用組件
│   │   ├── common/                      # 通用組件
│   │   │   ├── Header.vue
│   │   │   ├── Sidebar.vue
│   │   │   ├── Footer.vue
│   │   │   └── LoadingSpinner.vue
│   │   │
│   │   ├── forms/                       # 表單組件
│   │   │   ├── LoginForm.vue
│   │   │   ├── GroupForm.vue
│   │   │   ├── TransactionForm.vue
│   │   │   └── SplitEditor.vue
│   │   │
│   │   ├── cards/                       # 卡片組件
│   │   │   ├── GroupCard.vue
│   │   │   ├── TransactionCard.vue
│   │   │   └── SettlementCard.vue
│   │   │
│   │   ├── charts/                      # 圖表組件
│   │   │   ├── CategoryChart.vue
│   │   │   ├── MemberChart.vue
│   │   │   └── TrendChart.vue
│   │   │
│   │   └── modals/                      # 對話框組件
│   │       ├── ConfirmDialog.vue
│   │       ├── GroupInviteModal.vue
│   │       └── SettlementModal.vue
│   │
│   ├── pages/                           # 頁面組件
│   │   ├── auth/
│   │   │   ├── LoginPage.vue
│   │   │   └── RegisterPage.vue
│   │   │
│   │   ├── groups/
│   │   │   ├── GroupsListPage.vue
│   │   │   ├── GroupDetailPage.vue
│   │   │   ├── CreateGroupPage.vue
│   │   │   └── GroupSettingsPage.vue
│   │   │
│   │   ├── transactions/
│   │   │   ├── TransactionsPage.vue
│   │   │   └── AddTransactionPage.vue
│   │   │
│   │   ├── settlements/
│   │   │   ├── SettlementsPage.vue
│   │   │   ├── SettlementHistoryPage.vue
│   │   │   └── SettlementDetailPage.vue
│   │   │
│   │   ├── statistics/
│   │   │   ├── StatisticsPage.vue
│   │   │   ├── MemberStatsPage.vue
│   │   │   └── CategoryStatsPage.vue
│   │   │
│   │   ├── profile/
│   │   │   └── ProfilePage.vue
│   │   │
│   │   └── NotFoundPage.vue
│   │
│   ├── stores/                          # Pinia 狀態管理
│   │   ├── index.ts
│   │   ├── modules/
│   │   │   ├── auth.ts                  # 認證狀態
│   │   │   ├── groups.ts                # 群組狀態
│   │   │   ├── transactions.ts          # 交易狀態
│   │   │   ├── settlements.ts           # 結算狀態
│   │   │   ├── statistics.ts            # 統計狀態
│   │   │   └── ui.ts                    # UI 狀態
│   │   │
│   │   └── composables/                 # 可組合函數
│   │       ├── useAuth.ts
│   │       ├── useGroups.ts
│   │       ├── useTransactions.ts
│   │       ├── useSettlements.ts
│   │       ├── useStatistics.ts
│   │       └── usePagination.ts
│   │
│   ├── services/                        # API 服務層
│   │   ├── api/
│   │   │   ├── auth.ts                  # 認證 API
│   │   │   ├── users.ts                 # 用戶 API
│   │   │   ├── groups.ts                # 群組 API
│   │   │   ├── transactions.ts          # 交易 API
│   │   │   ├── settlements.ts           # 結算 API
│   │   │   └── statistics.ts            # 統計 API
│   │   │
│   │   ├── client.ts                    # Axios 客戶端配置
│   │   └── utils.ts                     # API 工具函數
│   │
│   ├── router/                          # Vue Router 配置
│   │   ├── index.ts                     # 路由主配置
│   │   ├── routes.ts                    # 路由定義
│   │   └── middleware.ts                # 路由中間件
│   │
│   ├── styles/                          # 全局樣式
│   │   ├── main.css
│   │   ├── variables.css                # CSS 變量
│   │   ├── utilities.css                # 工具類
│   │   └── tailwind.config.js           # Tailwind 配置
│   │
│   ├── utils/                           # 工具函數
│   │   ├── format.ts                    # 格式化工具
│   │   ├── validate.ts                  # 驗證工具
│   │   ├── constants.ts                 # 常量定義
│   │   ├── enums.ts                     # 枚舉定義
│   │   ├── localStorage.ts              # 本地存儲
│   │   ├── date.ts                      # 日期工具
│   │   └── currency.ts                  # 貨幣工具
│   │
│   ├── types/                           # TypeScript 類型定義
│   │   ├── index.ts
│   │   ├── api.ts                       # API 響應類型
│   │   ├── models.ts                    # 數據模型類型
│   │   ├── components.ts                # 組件 props 類型
│   │   └── store.ts                     # 狀態類型
│   │
│   └── config/                          # 配置文件
│       ├── env.ts                       # 環境配置
│       ├── api.ts                       # API 配置
│       └── constants.ts                 # 常量配置
│
├── public/                              # 靜態資源
│   ├── favicon.ico
│   ├── logo.png
│   └── images/
│
├── tests/                               # 測試文件
│   ├── unit/
│   ├── integration/
│   └── e2e/
│
├── package.json
├── vite.config.ts
├── tsconfig.json
├── tailwind.config.js
├── .env.example
├── .eslintrc.cjs
├── .prettierrc
└── README.md
```

---

## 技術棧

### 核心框架
- **Vue.js 3** - 前端框架
- **TypeScript** - 類型安全
- **Vite** - 快速構建工具
- **Pinia** - 狀態管理
- **Vue Router 4** - 路由管理

### UI 和 樣式
- **Tailwind CSS** - 工具類樣式框架
- **Element Plus** - Vue 3 UI 組件庫
- **ECharts** - 圖表庫
- **Heroicons** - 圖標庫

### HTTP 和 數據
- **Axios** - HTTP 客戶端
- **VueUse** - Vue 3 工具庫
- **Day.js** - 日期處理

### 開發工具
- **ESLint** - 代碼檢查
- **Prettier** - 代碼格式化
- **Vitest** - 單元測試
- **Cypress** - E2E 測試

---

## 核心概念

### 1. 組件設計

#### 單文件組件 (SFC)
```vue
<template>
  <div class="group-card">
    <h3>{{ group.name }}</h3>
    <p>{{ group.description }}</p>
    <div class="actions">
      <button @click="handleEdit">編輯</button>
      <button @click="handleDelete">刪除</button>
    </div>
  </div>
</template>

<script setup lang="ts">
import { defineProps, defineEmits } from 'vue'
import type { Group } from '@/types/models'

defineProps<{
  group: Group
}>()

const emit = defineEmits<{
  edit: [group: Group]
  delete: [groupId: string]
}>()

const handleEdit = () => {
  emit('edit', group)
}

const handleDelete = () => {
  emit('delete', group.id)
}
</script>

<style scoped>
.group-card {
  padding: 1rem;
  border: 1px solid #e5e7eb;
  border-radius: 0.5rem;
}
</style>
```

### 2. 狀態管理 (Pinia)

```typescript
// stores/modules/groups.ts
import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import type { Group, GroupMember } from '@/types/models'
import * as groupsApi from '@/services/api/groups'

export const useGroupsStore = defineStore('groups', () => {
  const groups = ref<Group[]>([])
  const currentGroup = ref<Group | null>(null)
  const members = ref<GroupMember[]>([])
  const loading = ref(false)
  const error = ref<string | null>(null)

  // 計算屬性
  const currentGroupMembers = computed(() => {
    return members.value.filter(m => m.group_id === currentGroup.value?.id)
  })

  // 方法
  const fetchGroups = async () => {
    loading.value = true
    try {
      const response = await groupsApi.getGroups()
      groups.value = response.data
      error.value = null
    } catch (err) {
      error.value = '獲取群組失敗'
    } finally {
      loading.value = false
    }
  }

  const createGroup = async (data: Partial<Group>) => {
    loading.value = true
    try {
      const response = await groupsApi.createGroup(data)
      groups.value.push(response.data)
      error.value = null
      return response.data
    } catch (err) {
      error.value = '創建群組失敗'
      throw err
    } finally {
      loading.value = false
    }
  }

  return {
    groups,
    currentGroup,
    members,
    loading,
    error,
    currentGroupMembers,
    fetchGroups,
    createGroup
  }
})
```

### 3. 組合函數 (Composables)

```typescript
// stores/composables/useGroups.ts
import { ref, computed } from 'vue'
import { useGroupsStore } from '@/stores/modules/groups'

export function useGroups() {
  const store = useGroupsStore()
  const searchQuery = ref('')
  const sortBy = ref('created_at')

  const filteredGroups = computed(() => {
    return store.groups
      .filter(g => 
        g.name.toLowerCase().includes(searchQuery.value.toLowerCase())
      )
      .sort((a, b) => {
        if (sortBy.value === 'name') {
          return a.name.localeCompare(b.name)
        }
        return new Date(b.created_at).getTime() - new Date(a.created_at).getTime()
      })
  })

  const handleSearch = (query: string) => {
    searchQuery.value = query
  }

  const handleSort = (field: string) => {
    sortBy.value = field
  }

  return {
    filteredGroups,
    searchQuery,
    sortBy,
    handleSearch,
    handleSort
  }
}
```

### 4. 路由配置

```typescript
// router/routes.ts
import type { RouteRecordRaw } from 'vue-router'
import { requireAuth } from './middleware'

export const routes: RouteRecordRaw[] = [
  {
    path: '/',
    redirect: '/app/groups'
  },
  {
    path: '/auth',
    component: () => import('@/layouts/AuthLayout.vue'),
    children: [
      {
        path: 'login',
        component: () => import('@/pages/auth/LoginPage.vue'),
        name: 'Login'
      },
      {
        path: 'register',
        component: () => import('@/pages/auth/RegisterPage.vue'),
        name: 'Register'
      }
    ]
  },
  {
    path: '/app',
    component: () => import('@/layouts/AppLayout.vue'),
    meta: { requireAuth: true },
    beforeEnter: requireAuth,
    children: [
      {
        path: 'groups',
        component: () => import('@/pages/groups/GroupsListPage.vue'),
        name: 'GroupsList'
      },
      {
        path: 'groups/:id',
        component: () => import('@/pages/groups/GroupDetailPage.vue'),
        name: 'GroupDetail'
      },
      {
        path: 'groups/create',
        component: () => import('@/pages/groups/CreateGroupPage.vue'),
        name: 'CreateGroup'
      },
      {
        path: 'transactions/:groupId',
        component: () => import('@/pages/transactions/TransactionsPage.vue'),
        name: 'Transactions'
      },
      {
        path: 'settlements/:groupId',
        component: () => import('@/pages/settlements/SettlementsPage.vue'),
        name: 'Settlements'
      },
      {
        path: 'statistics/:groupId',
        component: () => import('@/pages/statistics/StatisticsPage.vue'),
        name: 'Statistics'
      },
      {
        path: 'profile',
        component: () => import('@/pages/profile/ProfilePage.vue'),
        name: 'Profile'
      }
    ]
  },
  {
    path: '/:pathMatch(.*)*',
    component: () => import('@/pages/NotFoundPage.vue'),
    name: 'NotFound'
  }
]
```

### 5. API 服務層

```typescript
// services/api/groups.ts
import { api } from '@/services/client'
import type { Group, GroupMember } from '@/types/models'
import type { ApiResponse, PaginatedResponse } from '@/types/api'

export async function getGroups(page: number = 1, pageSize: number = 20) {
  const response = await api.get<ApiResponse<PaginatedResponse<Group>>>('/api/v1/groups', {
    params: { page, pageSize }
  })
  return response.data
}

export async function getGroupById(id: string) {
  const response = await api.get<ApiResponse<Group>>(`/api/v1/groups/${id}`)
  return response.data
}

export async function createGroup(data: Partial<Group>) {
  const response = await api.post<ApiResponse<Group>>('/api/v1/groups', data)
  return response.data
}

export async function updateGroup(id: string, data: Partial<Group>) {
  const response = await api.put<ApiResponse<Group>>(`/api/v1/groups/${id}`, data)
  return response.data
}

export async function deleteGroup(id: string) {
  const response = await api.delete<ApiResponse<null>>(`/api/v1/groups/${id}`)
  return response.data
}

export async function getGroupMembers(groupId: string) {
  const response = await api.get<ApiResponse<GroupMember[]>>(`/api/v1/groups/${groupId}/members`)
  return response.data
}
```

---

## 開發規範

### 命名規範
- **組件**：PascalCase (e.g., `GroupCard.vue`)
- **頁面**：PascalCase (e.g., `GroupsListPage.vue`)
- **文件**：kebab-case 或 camelCase
- **變量/函數**：camelCase
- **常量**：UPPER_SNAKE_CASE

### TypeScript 類型定義

```typescript
// types/models.ts
export interface User {
  id: string
  username: string
  email: string
  display_name: string
  avatar_url?: string
  created_at: string
  updated_at: string
}

export interface Group {
  id: string
  name: string
  description?: string
  owner_id: string
  currency: string
  created_at: string
  updated_at: string
}

export interface Transaction {
  id: string
  group_id: string
  paid_by_id: string
  description: string
  amount: number
  category: string
  split_type: 'equal' | 'percentage' | 'amount' | 'custom'
  transaction_date: string
  created_at: string
}

export interface Split {
  id: string
  transaction_id: string
  user_id: string
  amount: number
  percentage?: number
}

export interface Settlement {
  id: string
  group_id: string
  debtor_id: string
  creditor_id: string
  amount: number
  status: 'pending' | 'settled' | 'cancelled'
  created_at: string
}
```

### 環境變量配置

```env
# .env
VITE_API_BASE_URL=http://localhost:8000
VITE_APP_NAME=ExpenseSharing

# .env.production
VITE_API_BASE_URL=https://api.example.com
VITE_APP_NAME=ExpenseSharing
```

### 代碼風格

- 使用 **ESLint** 進行代碼檢查
- 使用 **Prettier** 進行代碼格式化
- 提交前運行 `npm run lint:fix`

### 組件最佳實踐

1. **使用 `<script setup>` 語法**
2. **props 和 emits 類型定義**
3. **使用組合函數提取邏輯**
4. **為異步操作使用加載和錯誤狀態**
5. **添加 JSDoc 註釋**

---

## 常用命令

```bash
# 開發
npm run dev

# 構建
npm run build

# 預覽
npm run preview

# 代碼檢查
npm run lint

# 格式化代碼
npm run lint:fix

# 運行測試
npm run test

# 運行 E2E 測試
npm run test:e2e
```

---

## 更新日誌

- **2026-04-10**: Vue 3 前端架構完整文檔
