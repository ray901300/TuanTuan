import { createRouter, createWebHistory } from 'vue-router'
import type { RouteRecordRaw } from 'vue-router'
import type { NavigationGuardNext, RouteLocationNormalizedLoaded } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const routes: RouteRecordRaw[] = [
  {
    path: '/',
    redirect: '/app/dashboard'
  },
  {
    path: '/auth',
    component: () => import('@/layouts/AuthLayout.vue'),
    children: [
      {
        path: 'login',
        component: () => import('@/pages/auth/LoginPage.vue'),
        name: 'Login',
        meta: { requiresGuest: true }
      },
      {
        path: 'register',
        component: () => import('@/pages/auth/RegisterPage.vue'),
        name: 'Register',
        meta: { requiresGuest: true }
      }
    ]
  },
  {
    path: '/app',
    component: () => import('@/layouts/AppLayout.vue'),
    meta: { requiresAuth: true },
    children: [
      {
        path: 'dashboard',
        component: () => import('@/pages/DashboardPage.vue'),
        name: 'Dashboard'
      },
      {
        path: 'split',
        redirect: '/app/split/groups'
      },
      {
        path: 'split/groups',
        component: () => import('@/pages/groups/GroupsListPage.vue'),
        name: 'GroupsList'
      },
      {
        path: 'split/groups/create',
        component: () => import('@/pages/groups/CreateGroupPage.vue'),
        name: 'CreateGroup'
      },
      {
        path: 'split/groups/:id/transactions',
        component: () => import('@/pages/transactions/TransactionsPage.vue'),
        name: 'GroupTransactions'
      },
      {
        path: 'split/groups/:id/transactions/create',
        component: () => import('@/pages/transactions/CreateTransactionPage.vue'),
        name: 'CreateTransaction'
      },
      {
        path: 'split/groups/:id/transactions/:transactionId',
        component: () => import('@/pages/transactions/TransactionDetailPage.vue'),
        name: 'TransactionDetail'
      },
      {
        path: 'split/groups/:id/settlement',
        component: () => import('@/pages/transactions/SettlementPage.vue'),
        name: 'GroupSettlement'
      },
      {
        path: 'split/groups/:id/manage',
        component: () => import('@/pages/groups/ManageMembersPage.vue'),
        name: 'ManageMembers'
      },
      {
        path: 'split/groups/:id',
        component: () => import('@/pages/groups/GroupDetailPage.vue'),
        name: 'GroupDetail'
      },
      {
        path: 'groups',
        redirect: '/app/split/groups'
      },
      {
        path: 'groups/create',
        redirect: '/app/split/groups/create'
      },
      {
        path: 'groups/:id/transactions',
        redirect: (to) => `/app/split/groups/${to.params.id}/transactions`
      },
      {
        path: 'groups/:id/transactions/create',
        redirect: (to) => `/app/split/groups/${to.params.id}/transactions/create`
      },
      {
        path: 'groups/:id/transactions/:transactionId',
        redirect: (to) => `/app/split/groups/${to.params.id}/transactions/${to.params.transactionId}`
      },
      {
        path: 'groups/:id/settlement',
        redirect: (to) => `/app/split/groups/${to.params.id}/settlement`
      },
      {
        path: 'groups/:id/manage',
        redirect: (to) => `/app/split/groups/${to.params.id}/manage`
      },
      {
        path: 'groups/:id',
        redirect: (to) => `/app/split/groups/${to.params.id}`
      }
    ]
  },
  {
    path: '/:pathMatch(.*)*',
    component: () => import('@/pages/NotFoundPage.vue'),
    name: 'NotFound'
  }
]

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes
})

// 路由守衛
router.beforeEach((to: RouteLocationNormalizedLoaded, _from: RouteLocationNormalizedLoaded, next: NavigationGuardNext) => {
  const authStore = useAuthStore()
  const requiresAuth = to.matched.some((record) => record.meta.requiresAuth)
  const requiresGuest = to.matched.some((record) => record.meta.requiresGuest)

  if (requiresAuth && !authStore.isAuthenticated) {
    next({ name: 'Login' })
  } else if (requiresGuest && authStore.isAuthenticated) {
    next({ name: 'Dashboard' })
  } else {
    next()
  }
})

export default router
