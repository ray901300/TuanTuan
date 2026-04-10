<template>
  <div class="app">
    <router-view />
  </div>
</template>

<script setup lang="ts">
import { watch } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const router = useRouter()
const authStore = useAuthStore()

// 監聽認證狀態
watch(
  () => authStore.isAuthenticated,
  (isAuthenticated) => {
    if (!isAuthenticated && router.currentRoute.value.meta.requiresAuth) {
      router.push({ name: 'Login' })
    }
  }
)
</script>

<style scoped>
.app {
  width: 100%;
  height: 100%;
}
</style>
