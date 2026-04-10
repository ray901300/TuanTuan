<template>
  <div class="min-h-screen bg-slate-100">
    <header class="bg-white shadow-sm">
      <div class="mx-auto flex items-center justify-between px-6 py-4 max-w-7xl">
        <div>
          <p class="text-xs font-medium uppercase tracking-widest text-blue-600">TuanTuan</p>
          <h1 class="text-xl font-semibold text-slate-900">團團</h1>
        </div>
        <div class="flex items-center gap-4">
          <nav class="space-x-4 text-sm">
            <RouterLink to="/app/dashboard" class="text-slate-600 hover:text-slate-900">工作台</RouterLink>
            <RouterLink to="/app/split/groups" class="text-slate-600 hover:text-slate-900">分帳群組</RouterLink>
            <RouterLink to="/app/split/groups/create" class="text-slate-600 hover:text-slate-900">新增群組</RouterLink>
          </nav>
          <div class="hidden text-sm text-slate-500 md:block">
            {{ currentUsername || '已登入使用者' }}
          </div>
          <button
            type="button"
            class="rounded-lg border border-slate-300 px-3 py-1.5 text-sm text-slate-700 hover:bg-slate-50"
            @click="handleLogout"
          >
            登出
          </button>
        </div>
      </div>
    </header>
    <main class="mx-auto max-w-7xl px-6 py-8">
      <RouterView />
    </main>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { RouterLink, RouterView, useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const router = useRouter()
const authStore = useAuthStore()

const currentUsername = computed(() => authStore.username)

const handleLogout = () => {
  authStore.logout()
  router.push({ name: 'Login' })
}
</script>

<style scoped>
</style>
