<template>
  <div class="space-y-8">
    <section class="rounded-2xl bg-gradient-to-r from-blue-600 to-cyan-600 p-8 text-white shadow-sm">
      <p class="text-sm/6 opacity-90">團團工作台</p>
      <h1 class="mt-2 text-3xl font-bold">歡迎回來，{{ displayName }}</h1>
      <p class="mt-3 text-sm opacity-90">在這裡快速進入各個功能模組，分帳只是其中之一。</p>
    </section>

    <section>
      <h2 class="mb-4 text-xl font-semibold text-slate-800">功能模組</h2>
      <div class="grid gap-4 md:grid-cols-2 xl:grid-cols-3">
        <RouterLink
          to="/app/split/groups"
          class="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm transition hover:-translate-y-0.5 hover:border-blue-300 hover:shadow"
        >
          <p class="text-sm font-medium text-blue-600">Split</p>
          <h3 class="mt-2 text-lg font-semibold text-slate-900">多人記帳分帳</h3>
          <p class="mt-2 text-sm text-slate-500">管理群組、交易與結算，快速掌握每個人的收支關係。</p>
          <p class="mt-4 text-sm font-medium text-slate-700">前往分帳模組 →</p>
        </RouterLink>

        <div class="rounded-2xl border border-dashed border-slate-300 bg-slate-50 p-6">
          <p class="text-sm font-medium text-slate-500">Budget</p>
          <h3 class="mt-2 text-lg font-semibold text-slate-700">預算規劃（即將推出）</h3>
          <p class="mt-2 text-sm text-slate-500">設定月預算與分類目標，追蹤花費進度。</p>
        </div>

        <div class="rounded-2xl border border-dashed border-slate-300 bg-slate-50 p-6">
          <p class="text-sm font-medium text-slate-500">Reports</p>
          <h3 class="mt-2 text-lg font-semibold text-slate-700">報表分析（即將推出）</h3>
          <p class="mt-2 text-sm text-slate-500">查看每月趨勢與分帳統計，做更好的金流決策。</p>
        </div>
      </div>
    </section>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { RouterLink } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const authStore = useAuthStore()

const displayName = computed(() => {
  return authStore.user?.display_name || authStore.user?.username || '使用者'
})
</script>
