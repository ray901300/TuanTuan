<template>
  <div class="space-y-6">
    <div class="flex flex-col gap-4 md:flex-row md:items-center md:justify-between">
      <div>
        <h1 class="text-3xl font-bold">結算結果</h1>
        <p class="text-slate-500">自動計算群組內債務轉帳建議</p>
      </div>
      <RouterLink :to="`/app/split/groups/${groupId}/transactions`" class="rounded-lg bg-slate-100 px-4 py-2 text-slate-700 hover:bg-slate-200">返回交易列表</RouterLink>
    </div>

    <div v-if="loading" class="text-slate-500">載入中...</div>
    <div v-if="error" class="text-red-600">{{ error }}</div>

    <div v-if="settlement" class="grid gap-4">
      <div class="rounded-2xl bg-white p-6 shadow-sm">
        <h2 class="text-xl font-semibold mb-4">總應轉帳金額</h2>
        <p class="text-3xl font-bold text-slate-800">{{ formatMoney(settlement.total_amount) }}</p>
      </div>

      <div class="rounded-2xl bg-white p-6 shadow-sm">
        <h2 class="text-xl font-semibold mb-4">轉帳建議</h2>
        <div v-if="settlement.transfers.length === 0" class="text-slate-500">目前不需要任何轉帳。</div>
        <ul class="space-y-3">
          <li v-for="transfer in settlement.transfers" :key="`${transfer.from_user_id}-${transfer.to_user_id}-${transfer.amount}`" class="rounded-xl border border-slate-200 p-4">
            <p class="font-medium">{{ displayUserName(transfer.from_user_id) }} → {{ displayUserName(transfer.to_user_id) }}</p>
            <p class="text-slate-500">金額：{{ formatMoney(transfer.amount) }}</p>
          </li>
        </ul>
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
const { settlement, loading, error } = storeToRefs(transactionStore)
const { loadSettlement } = transactionStore
const groupStore = useGroupStore()
const { members: groupMembers } = storeToRefs(groupStore)
const { loadGroup } = groupStore

onMounted(() => {
  if (groupId) {
    loadSettlement(groupId)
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
</script>
