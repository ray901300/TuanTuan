<template>
  <div class="space-y-6">
    <div class="flex flex-col gap-4 md:flex-row md:items-center md:justify-between">
      <div>
        <h1 class="text-3xl font-bold">交易紀錄</h1>
        <p class="text-slate-500">檢視本群組的所有支出明細</p>
      </div>
      <div class="flex flex-wrap gap-3">
        <RouterLink :to="`/app/split/groups/${groupId}/settlement`" class="rounded-lg bg-teal-600 px-4 py-2 text-white hover:bg-teal-700">查看結算</RouterLink>
        <RouterLink :to="`/app/split/groups/${groupId}`" class="rounded-lg bg-slate-100 px-4 py-2 text-slate-700 hover:bg-slate-200">返回群組</RouterLink>
        <RouterLink :to="`/app/split/groups/${groupId}/transactions/create`" class="rounded-lg bg-blue-600 px-4 py-2 text-white hover:bg-blue-700">新增交易</RouterLink>
      </div>
    </div>

    <div v-if="loading" class="text-slate-500">載入中...</div>
    <div v-if="error" class="text-red-600">{{ error }}</div>

    <div v-if="transactions.length === 0 && !loading" class="rounded-2xl border border-dashed border-slate-300 p-8 text-center text-slate-500">
      目前尚無交易紀錄，請新增一筆支出。
    </div>

    <div class="grid gap-4">
      <div v-for="tx in transactions" :key="tx.id" class="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">
        <div class="flex flex-col gap-3 md:flex-row md:items-center md:justify-between">
          <div>
            <h2 class="text-xl font-semibold">{{ tx.title }}</h2>
            <p class="text-slate-500">付款人：{{ displayUserName(tx.payer_id) }} | 金額：{{ formatMoney(tx.amount) }} {{ tx.currency }}</p>
            <p v-if="tx.description" class="mt-2 text-sm text-slate-500">{{ tx.description }}</p>
          </div>
          <RouterLink :to="`/app/split/groups/${groupId}/transactions/${tx.id}`" class="rounded-lg bg-slate-100 px-3 py-2 text-slate-700 hover:bg-slate-200">查看詳情</RouterLink>
        </div>
        <div class="mt-4 text-sm text-slate-500">支付時間：{{ formatDate(tx.paid_at) }}</div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { onMounted } from 'vue'
import { storeToRefs } from 'pinia'
import { useRoute } from 'vue-router'
import { useTransactionStore } from '@/stores/transaction'
import { useGroupStore } from '@/stores/group'
import { RouterLink } from 'vue-router'

const route = useRoute()
const groupId = route.params.id as string
const transactionStore = useTransactionStore()
const { transactions, loading, error } = storeToRefs(transactionStore)
const { loadTransactions } = transactionStore
const groupStore = useGroupStore()
const { members: groupMembers } = storeToRefs(groupStore)
const { loadGroup } = groupStore

onMounted(() => {
  if (groupId) {
    loadTransactions(groupId)
    loadGroup(groupId)
  }
})

const displayUserName = (userId: string) => {
  const member = groupMembers.value.find((item) => item.user_id === userId)
  return member?.user?.display_name || member?.user?.username || userId
}

const formatMoney = (value: number) => {
  return new Intl.NumberFormat('zh-TW', { style: 'currency', currency: 'TWD' }).format(value)
}

const formatDate = (value: string) => {
  return new Date(value).toLocaleString('zh-TW', { hour12: false })
}
</script>
