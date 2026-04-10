import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import type { UserResponse } from '@/types/auth'
import * as authApi from '@/services/api/auth'

export const useAuthStore = defineStore('auth', () => {
  const user = ref<UserResponse | null>(authApi.getCurrentUser())
  const token = ref<string | null>(authApi.getAccessToken())
  const loading = ref(false)
  const error = ref<string | null>(null)

  // 計算屬性
  const isAuthenticated = computed(() => !!token.value)
  const userId = computed(() => user.value?.id)
  const username = computed(() => user.value?.username)

  // 方法
  const login = async (username: string, password: string) => {
    loading.value = true
    error.value = null
    try {
      const response = await authApi.login({ username, password })
      token.value = response.access_token
      user.value = response.user
      authApi.setAccessToken(response.access_token)
      authApi.setUser(response.user)
    } catch (err: any) {
      error.value = err.response?.data?.message || '登錄失敗'
      throw err
    } finally {
      loading.value = false
    }
  }

  const register = async (username: string, email: string, password: string, displayName?: string) => {
    loading.value = true
    error.value = null
    try {
      const response = await authApi.register({
        username,
        email,
        password,
        display_name: displayName
      })
      return response
    } catch (err: any) {
      error.value = err.response?.data?.message || '註冊失敗'
      throw err
    } finally {
      loading.value = false
    }
  }

  const logout = () => {
    authApi.logout()
    token.value = null
    user.value = null
    error.value = null
  }

  const clearError = () => {
    error.value = null
  }

  return {
    // 狀態
    user,
    token,
    loading,
    error,
    // 計算屬性
    isAuthenticated,
    userId,
    username,
    // 方法
    login,
    register,
    logout,
    clearError
  }
})
