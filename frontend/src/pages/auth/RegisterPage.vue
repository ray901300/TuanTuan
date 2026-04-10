<template>
  <div>
    <h1 class="text-2xl font-bold mb-6">建立新帳號</h1>
    <form @submit.prevent="submitForm" class="space-y-4">
      <div>
        <label class="block text-sm font-medium text-slate-700">使用者名稱</label>
        <input v-model="username" class="mt-1 w-full rounded-lg border border-slate-300 px-4 py-2" placeholder="請輸入使用者名稱" />
      </div>
      <div>
        <label class="block text-sm font-medium text-slate-700">電子郵件</label>
        <input v-model="email" type="email" class="mt-1 w-full rounded-lg border border-slate-300 px-4 py-2" placeholder="請輸入電子郵件" />
      </div>
      <div>
        <label class="block text-sm font-medium text-slate-700">密碼</label>
        <input v-model="password" type="password" class="mt-1 w-full rounded-lg border border-slate-300 px-4 py-2" placeholder="請輸入密碼" />
      </div>
      <div>
        <label class="block text-sm font-medium text-slate-700">顯示名稱</label>
        <input v-model="displayName" class="mt-1 w-full rounded-lg border border-slate-300 px-4 py-2" placeholder="選填" />
      </div>
      <p v-if="error" class="text-sm text-red-600">{{ error }}</p>
      <button type="submit" class="w-full rounded-lg bg-blue-600 text-white px-4 py-2 hover:bg-blue-700">建立帳號</button>
    </form>
    <p class="mt-4 text-sm text-slate-500">
      已有帳號？
      <RouterLink to="/auth/login" class="text-blue-600 hover:underline">登入</RouterLink>
    </p>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const router = useRouter()
const authStore = useAuthStore()
const username = ref('')
const email = ref('')
const password = ref('')
const displayName = ref('')
const error = ref('')

const submitForm = async () => {
  error.value = ''
  try {
    await authStore.register(username.value, email.value, password.value, displayName.value)
    router.push({ name: 'Login' })
  } catch (err: any) {
    error.value = err.response?.data?.message || '註冊失敗'
  }
}
</script>
