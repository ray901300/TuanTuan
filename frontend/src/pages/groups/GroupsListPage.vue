<template>
  <div>
    <div class="flex items-center justify-between mb-6">
      <div>
        <h1 class="text-3xl font-bold">我的群組</h1>
        <p class="text-slate-600">管理你加入或擁有的分帳群組</p>
      </div>
      <RouterLink to="/app/split/groups/create" class="rounded-lg bg-blue-600 px-4 py-2 text-white hover:bg-blue-700">建立新群組</RouterLink>
    </div>

    <div v-if="loading" class="text-slate-500">載入中...</div>
    <div v-if="error" class="text-red-600">{{ error }}</div>

    <div v-if="!loading && groups.length === 0" class="rounded-2xl border border-dashed border-slate-300 p-8 text-center text-slate-500">
      目前尚未有任何群組，先建立一個吧。
    </div>

    <div v-if="groups.length > 0" class="grid gap-4 md:grid-cols-2">
      <div v-for="group in groups" :key="group.id" class="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">
        <div class="flex items-start justify-between gap-4">
          <div>
            <h2 class="text-xl font-semibold">{{ group.name }}</h2>
            <p class="text-slate-500 mt-2">{{ group.description || '尚未提供描述' }}</p>
          </div>
          <RouterLink :to="`/app/split/groups/${group.id}`" class="rounded-lg bg-slate-100 px-3 py-2 text-sm text-slate-700 hover:bg-slate-200">查看</RouterLink>
        </div>
        <div class="mt-4 text-sm text-slate-500">
          建立時間：{{ formatDate(group.created_at) }}
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { onMounted } from 'vue'
import { storeToRefs } from 'pinia'
import { useGroupStore } from '@/stores/group'
import { RouterLink } from 'vue-router'

const groupStore = useGroupStore()
const { groups, loading, error } = storeToRefs(groupStore)
const { loadGroups } = groupStore

onMounted(() => {
  loadGroups()
})

const formatDate = (value: string) => {
  return new Date(value).toLocaleString('zh-TW', { hour12: false })
}
</script>
