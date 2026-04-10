<template>
  <div class="space-y-6">
    <div class="space-y-2 text-center">
      <p class="inline-flex rounded-full bg-blue-50 px-3 py-1 text-xs font-medium text-blue-600">團團 TuanTuan</p>
      <h1 class="text-3xl font-bold text-slate-900">歡迎回來</h1>
      <p class="text-sm text-slate-500">登入後即可查看群組、交易與結算資料</p>
    </div>

    <form @submit.prevent="handleLogin" class="space-y-4">
      <div>
        <label for="username" class="mb-1 block text-sm font-medium text-slate-700">用戶名</label>
        <input
          id="username"
          v-model="formData.username"
          type="text"
          autocomplete="username"
          class="w-full rounded-xl border border-slate-300 px-4 py-2.5 text-slate-900 placeholder:text-slate-400 focus:border-blue-500 focus:outline-none focus:ring-2 focus:ring-blue-100"
          placeholder="請輸入用戶名"
          required
        />
      </div>

      <div>
        <label for="password" class="mb-1 block text-sm font-medium text-slate-700">密碼</label>
        <div class="relative">
          <input
            id="password"
            v-model="formData.password"
            :type="showPassword ? 'text' : 'password'"
            autocomplete="current-password"
            class="w-full rounded-xl border border-slate-300 px-4 py-2.5 pr-16 text-slate-900 placeholder:text-slate-400 focus:border-blue-500 focus:outline-none focus:ring-2 focus:ring-blue-100"
            placeholder="請輸入密碼"
            required
          />
          <button
            type="button"
            class="absolute inset-y-0 right-2 my-auto rounded-md px-2 text-xs font-medium text-slate-500 hover:bg-slate-100"
            @click="showPassword = !showPassword"
          >
            {{ showPassword ? '隱藏' : '顯示' }}
          </button>
        </div>
      </div>

      <button
        type="submit"
        class="w-full rounded-xl bg-blue-600 px-4 py-2.5 font-medium text-white transition hover:bg-blue-700 disabled:cursor-not-allowed disabled:bg-slate-400"
        :disabled="authStore.loading"
      >
        {{ authStore.loading ? '登入中...' : '登入' }}
      </button>
    </form>

    <div v-if="authStore.error" class="rounded-xl border border-red-200 bg-red-50 px-4 py-3 text-sm text-red-700">
      {{ authStore.error }}
    </div>

    <div class="rounded-xl border border-slate-200 bg-slate-50 px-4 py-3 text-xs text-slate-500">
      請使用你註冊的帳號密碼登入，成功後會自動導向團團工作台。
    </div>

    <p class="text-center text-sm text-slate-500">
      還沒有帳號？
      <RouterLink to="/auth/register" class="font-medium text-blue-600 hover:underline">立即註冊</RouterLink>
    </p>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { RouterLink, useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const router = useRouter()
const authStore = useAuthStore()

const formData = ref({
  username: '',
  password: ''
})
const showPassword = ref(false)

const handleLogin = async () => {
  try {
    await authStore.login(formData.value.username, formData.value.password)
    router.push('/app/dashboard')
  } catch (_error) {
    return
  }
}
</script>
