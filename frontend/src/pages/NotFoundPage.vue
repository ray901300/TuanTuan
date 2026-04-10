<template>
  <div class="min-h-screen flex items-center justify-center bg-slate-100 px-4">
    <div class="max-w-xl text-center">
      <h1 class="text-5xl font-bold text-slate-800 mb-4">404</h1>
      <p class="text-lg text-slate-600 mb-6">找不到您要的頁面。</p>
      <RouterLink to="/app/dashboard" class="rounded-lg bg-slate-800 text-white px-5 py-3 hover:bg-slate-900">回到工作台</RouterLink>
    </div>
  </div>
</template>

<script setup lang="ts">
import { RouterLink } from 'vue-router'
</script>
