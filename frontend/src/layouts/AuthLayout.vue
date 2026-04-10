<template>
  <div class="min-h-screen bg-slate-100 flex items-center justify-center px-4 py-8">
    <div class="w-full max-w-md bg-white rounded-2xl shadow-lg p-8">
      <div class="mb-6 text-center">
        <p class="text-xs font-medium uppercase tracking-widest text-blue-600">TuanTuan</p>
        <h1 class="text-2xl font-bold text-slate-900">團團</h1>
      </div>
      <RouterView />
    </div>
  </div>
</template>

<script setup lang="ts">
import { RouterView } from 'vue-router'
</script>

<style scoped>
</style>
