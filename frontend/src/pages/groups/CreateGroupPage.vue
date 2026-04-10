<template>
  <div class="max-w-2xl">
    <h1 class="text-3xl font-bold mb-4">建立新群組</h1>
    <form @submit.prevent="submitForm" class="space-y-6 rounded-2xl bg-white p-6 shadow-sm">
      <div>
        <label class="block text-slate-700 font-medium mb-2">群組名稱</label>
        <input v-model="name" type="text" class="w-full rounded-xl border border-slate-300 px-4 py-3" placeholder="輸入群組名稱" />
      </div>
      <div>
        <label class="block text-slate-700 font-medium mb-2">群組描述</label>
        <textarea v-model="description" class="w-full rounded-xl border border-slate-300 px-4 py-3" rows="4" placeholder="輸入群組描述（選填）"></textarea>
      </div>
      <div class="flex items-center gap-3">
        <button type="submit" class="rounded-xl bg-blue-600 px-5 py-3 text-white hover:bg-blue-700">建立</button>
        <RouterLink to="/app/split/groups" class="text-slate-600 hover:text-slate-900">返回群組列表</RouterLink>
      </div>
      <p v-if="error" class="text-sm text-red-600">{{ error }}</p>
    </form>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useGroupStore } from '@/stores/group'
import { RouterLink } from 'vue-router'

const router = useRouter()
const groupStore = useGroupStore()
const name = ref('')
const description = ref('')
const error = ref('')

const submitForm = async () => {
  error.value = ''
  const normalizedName = name.value.trim()

  if (!normalizedName) {
    error.value = '請輸入群組名稱'
    return
  }

  if (normalizedName.length < 3) {
    error.value = '群組名稱至少需要 3 個字元'
    return
  }

  try {
    const group = await groupStore.createGroup({ name: normalizedName, description: description.value.trim() })
    router.push({ name: 'GroupDetail', params: { id: group.id } })
  } catch (err: unknown) {
    if (typeof err === 'object' && err !== null) {
      const data = (err as { response?: { data?: { message?: string; detail?: unknown } } }).response?.data
      if (typeof data?.detail === 'string') {
        error.value = data.detail
        return
      }
      if (Array.isArray(data?.detail) && data?.detail.length > 0) {
        const firstMessage = (data.detail[0] as { msg?: string })?.msg
        error.value = firstMessage || '建立群組失敗'
        return
      }
      error.value = data?.message || '建立群組失敗'
      return
    }
    error.value = '建立群組失敗'
  }
}
</script>
