<template>
  <div class="space-y-6">
    <div class="flex flex-col gap-4 md:flex-row md:items-center md:justify-between">
      <div>
        <h1 class="text-3xl font-bold">交易詳細</h1>
        <p class="text-slate-500">檢視交易分帳明細與付款資訊</p>
      </div>
      <RouterLink :to="`/app/split/groups/${groupId}/transactions`" class="rounded-lg bg-slate-100 px-4 py-2 text-slate-700 hover:bg-slate-200">返回交易列表</RouterLink>
    </div>

    <div v-if="loading" class="text-slate-500">載入中...</div>
    <div v-if="error" class="text-red-600">{{ error }}</div>

    <div v-if="transaction" class="grid gap-6">
      <div class="rounded-2xl bg-white p-6 shadow-sm">
        <h2 class="text-xl font-semibold mb-4">基本資訊</h2>
        <dl class="grid gap-3 text-slate-600">
          <div><dt class="font-medium">標題</dt><dd>{{ transaction.title }}</dd></div>
          <div><dt class="font-medium">付款人</dt><dd>{{ displayUserName(transaction.payer_id) }}</dd></div>
          <div><dt class="font-medium">金額</dt><dd>{{ formatMoney(transaction.amount) }} {{ transaction.currency }}</dd></div>
          <div><dt class="font-medium">分帳方式</dt><dd>{{ transaction.split_type }}</dd></div>
          <div><dt class="font-medium">支付時間</dt><dd>{{ formatDate(transaction.paid_at) }}</dd></div>
        </dl>
      </div>
      <div class="rounded-2xl bg-white p-6 shadow-sm">
        <h2 class="text-xl font-semibold mb-4">分帳明細</h2>
        <table class="min-w-full text-left text-sm text-slate-600">
          <thead>
            <tr>
              <th class="border-b px-4 py-3">成員 ID</th>
              <th class="border-b px-4 py-3">金額</th>
              <th class="border-b px-4 py-3">比例</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="split in transaction.splits" :key="split.id" class="odd:bg-slate-50">
              <td class="border-b px-4 py-3">{{ displayUserName(split.user_id) }}</td>
              <td class="border-b px-4 py-3">{{ formatMoney(split.amount) }}</td>
              <td class="border-b px-4 py-3">{{ split.percentage ?? '-' }}</td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { storeToRefs } from 'pinia'
import { useRoute } from 'vue-router'
import { useTransactionStore } from '@/stores/transaction'
import { useGroupStore } from '@/stores/group'
import { RouterLink } from 'vue-router'
import type { TransactionResponse } from '@/types/transaction'

const route = useRoute()
const groupId = route.params.id as string
const transactionId = route.params.transactionId as string
const transactionStore = useTransactionStore()
const { loading, error } = storeToRefs(transactionStore)
const { getTransaction } = transactionStore
const groupStore = useGroupStore()
const { members: groupMembers } = storeToRefs(groupStore)
const { loadGroup } = groupStore
const transaction = ref<TransactionResponse | null>(null)

onMounted(async () => {
  if (groupId) {
    loadGroup(groupId)
  }
  if (transactionId) {
    transaction.value = await getTransaction(transactionId)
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
