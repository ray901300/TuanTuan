<template>
  <div class="space-y-6">
    <div class="flex flex-col gap-4 md:flex-row md:items-center md:justify-between">
      <div>
        <h1 class="text-3xl font-bold">{{ group?.name || '群組詳細' }}</h1>
        <p class="text-slate-500">{{ group?.description || '此群組尚未設定描述。' }}</p>
      </div>
      <div class="flex flex-wrap gap-3">
        <RouterLink :to="`/app/split/groups/${groupId}/transactions`" class="rounded-lg bg-blue-600 px-4 py-2 text-white hover:bg-blue-700">交易列表</RouterLink>
        <RouterLink :to="`/app/split/groups/${groupId}/settlement`" class="rounded-lg bg-teal-600 px-4 py-2 text-white hover:bg-teal-700">結算結果</RouterLink>
        <RouterLink :to="`/app/split/groups/${groupId}/manage`" class="rounded-lg bg-slate-800 px-4 py-2 text-white hover:bg-slate-900">管理成員</RouterLink>
        <button
          v-if="group && group.owner_id === currentUserId"
          type="button"
          class="rounded-lg bg-red-600 px-4 py-2 text-white hover:bg-red-700 disabled:cursor-not-allowed disabled:bg-red-300"
          :disabled="deleting"
          @click="handleDeleteGroup"
        >
          {{ deleting ? '刪除中...' : '刪除群組' }}
        </button>
        <RouterLink to="/app/split/groups" class="rounded-lg bg-slate-100 px-4 py-2 text-slate-700 hover:bg-slate-200">返回群組列表</RouterLink>
      </div>
    </div>

    <div v-if="loading" class="text-slate-500">載入中...</div>
    <div v-if="error" class="text-red-600">{{ error }}</div>
    <div v-if="deleteError" class="text-red-600">{{ deleteError }}</div>

    <div v-if="group" class="grid gap-6 md:grid-cols-2">
      <div class="rounded-2xl bg-white p-6 shadow-sm">
        <h2 class="text-xl font-semibold mb-4">群組資訊</h2>
        <dl class="space-y-3 text-slate-600">
          <div><dt class="font-medium">群組 ID</dt><dd>{{ group.id }}</dd></div>
          <div><dt class="font-medium">擁有者</dt><dd>{{ displayUserName(group.owner_id) }}</dd></div>
          <div><dt class="font-medium">建立時間</dt><dd>{{ formatDate(group.created_at) }}</dd></div>
        </dl>
      </div>
      <div class="rounded-2xl bg-white p-6 shadow-sm">
        <h2 class="text-xl font-semibold mb-4">成員列表</h2>
        <div v-if="members.length === 0" class="text-slate-500">此群組目前沒有成員。</div>
        <ul class="space-y-3">
          <li v-for="member in members" :key="member.id" class="rounded-xl border border-slate-200 p-4">
            <div class="flex items-center justify-between gap-4">
              <div>
                <p class="font-medium">{{ member.user?.display_name || member.user?.username || member.user_id }}</p>
                <p class="text-sm text-slate-500">帳號：{{ member.user?.username || '-' }}</p>
                <p class="text-sm text-slate-500">角色：{{ member.role }}</p>
              </div>
              <span class="rounded-full bg-slate-100 px-3 py-1 text-sm text-slate-700">{{ member.is_active ? '啟用' : '停用' }}</span>
            </div>
          </li>
        </ul>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed, onMounted, ref } from 'vue'
import { storeToRefs } from 'pinia'
import { useRoute, useRouter } from 'vue-router'
import { useGroupStore } from '@/stores/group'
import { useAuthStore } from '@/stores/auth'
import { RouterLink } from 'vue-router'

const route = useRoute()
const router = useRouter()
const groupId = route.params.id as string

const authStore = useAuthStore()
const { userId } = storeToRefs(authStore)

const groupStore = useGroupStore()
const { selectedGroup, members, loading, error } = storeToRefs(groupStore)
const { loadGroup, deleteGroup } = groupStore

const deleting = ref(false)
const deleteError = ref<string | null>(null)
const currentUserId = computed(() => userId.value || '')

onMounted(() => {
  if (groupId) {
    loadGroup(groupId)
  }
})

const group = selectedGroup

const displayUserName = (userId: string) => {
  const member = members.value.find((item) => item.user_id === userId)
  return member?.user?.display_name || member?.user?.username || userId
}

const formatDate = (value: string) => {
  return new Date(value).toLocaleString('zh-TW', { hour12: false })
}

const handleDeleteGroup = async () => {
  if (!group.value) {
    return
  }

  const shouldDelete = window.confirm(`確定要刪除群組「${group.value.name}」嗎？此操作無法復原。`)
  if (!shouldDelete) {
    return
  }

  deleteError.value = null
  deleting.value = true
  try {
    await deleteGroup(groupId)
    await router.push('/app/split/groups')
  } catch {
    deleteError.value = '刪除群組失敗，請稍後再試。'
  } finally {
    deleting.value = false
  }
}
</script>
