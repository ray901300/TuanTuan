<template>
  <div class="space-y-6">
    <div class="flex flex-col gap-4 md:flex-row md:items-center md:justify-between">
      <div>
        <h1 class="text-3xl font-bold">新增交易</h1>
        <p class="text-slate-500">建立支出並分配給群組成員</p>
      </div>
      <RouterLink :to="`/app/split/groups/${groupId}/transactions`" class="rounded-lg bg-slate-100 px-4 py-2 text-slate-700 hover:bg-slate-200">返回交易列表</RouterLink>
    </div>

    <form @submit.prevent="submitForm" class="grid gap-6 rounded-2xl bg-white p-6 shadow-sm">
      <div>
        <label class="block text-slate-700 font-medium mb-2">標題</label>
        <input v-model="title" type="text" class="w-full rounded-xl border border-slate-300 px-4 py-3" placeholder="例如：晚餐聚餐" />
      </div>

      <div>
        <label class="block text-slate-700 font-medium mb-2">金額</label>
        <input v-model.number="amount" type="number" min="0" step="0.01" class="w-full rounded-xl border border-slate-300 px-4 py-3" />
      </div>

      <div>
        <label class="block text-slate-700 font-medium mb-2">付款人</label>
        <select v-model="payerId" class="w-full rounded-xl border border-slate-300 px-4 py-3">
          <option value="" disabled>請選擇付款人</option>
          <option v-for="member in payerOptions" :key="member.user_id" :value="member.user_id">
            {{ member.user?.display_name || member.user?.username || member.user_id }}
          </option>
        </select>
      </div>

      <div>
        <label class="block text-slate-700 font-medium mb-2">分帳方式</label>
        <select v-model="splitType" class="w-full rounded-xl border border-slate-300 px-4 py-3">
          <option value="equal">等額</option>
          <option value="percentage">百分比</option>
          <option value="amount">金額</option>
          <option value="custom">自訂</option>
        </select>
      </div>
      <div>
        <label class="block text-slate-700 font-medium mb-2">參與者</label>
        <div class="grid gap-3 rounded-xl border border-slate-300 p-4 md:grid-cols-2">
          <label
            v-for="member in members"
            :key="member.id"
            class="flex items-center gap-3 rounded-lg border border-slate-200 px-3 py-2"
          >
            <input
              v-model="selectedParticipants"
              type="checkbox"
              :value="member.user_id"
              class="h-4 w-4"
            />
            <span class="text-slate-700">{{ member.user?.display_name || member.user?.username || member.user_id }}</span>
          </label>
        </div>
        <p v-if="members.length === 0" class="mt-2 text-sm text-amber-600">群組目前沒有成員資料，請先到成員管理頁新增成員。</p>
      </div>

      <div v-if="splitType !== 'equal'" class="space-y-3">
        <label class="block text-slate-700 font-medium">分帳明細</label>
        <div
          v-for="participantId in selectedParticipants"
          :key="participantId"
          class="grid gap-3 rounded-xl border border-slate-300 p-4 md:grid-cols-[1fr,180px] md:items-center"
        >
          <p class="text-slate-700">{{ getParticipantLabel(participantId) }}</p>
          <input
            v-model.number="splitValues[participantId]"
            type="number"
            min="0"
            step="0.01"
            class="rounded-xl border border-slate-300 px-4 py-2"
            :placeholder="splitType === 'percentage' ? '百分比' : '金額'"
          />
        </div>
        <p class="text-sm text-slate-500">
          <span v-if="splitType === 'percentage'">百分比分帳總和需為 100。</span>
          <span v-else>金額分帳總和需等於交易金額。</span>
        </p>
      </div>

      <div>
        <label class="block text-slate-700 font-medium mb-2">備註</label>
        <textarea v-model="description" rows="4" class="w-full rounded-xl border border-slate-300 px-4 py-3" placeholder="選填"></textarea>
      </div>

      <div class="flex items-center gap-3">
        <button type="submit" class="rounded-xl bg-blue-600 px-5 py-3 text-white hover:bg-blue-700" :disabled="submitting || members.length === 0">
          {{ submitting ? '送出中...' : '送出' }}
        </button>
        <span v-if="error" class="text-sm text-red-600">{{ error }}</span>
      </div>
    </form>
  </div>
</template>

<script setup lang="ts">
import { computed, onMounted, ref, watch } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { storeToRefs } from 'pinia'
import { useTransactionStore } from '@/stores/transaction'
import { useAuthStore } from '@/stores/auth'
import { useGroupStore } from '@/stores/group'
import { RouterLink } from 'vue-router'
import type { TransactionCreateRequest, TransactionSplitItem } from '@/types/transaction'
import type { GroupMemberResponse } from '@/types/group'

const router = useRouter()
const route = useRoute()
const groupId = route.params.id as string
const authStore = useAuthStore()
const transactionStore = useTransactionStore()
const groupStore = useGroupStore()
const { members } = storeToRefs(groupStore)
const { createTransaction } = transactionStore

const title = ref('')
const amount = ref(0)
const splitType = ref<'equal' | 'percentage' | 'amount' | 'custom'>('equal')
const payerId = ref('')
const selectedParticipants = ref<string[]>([])
const splitValues = ref<Record<string, number | null>>({})
const description = ref('')
const error = ref('')
const submitting = ref(false)

const payerOptions = computed<GroupMemberResponse[]>(() => {
  const source = members.value
  if (source.length > 0) {
    return source
  }
  if (authStore.userId) {
    return [
      {
        id: 'current-user-fallback',
        group_id: groupId,
        user_id: authStore.userId,
        role: 'member',
        is_active: true,
        joined_at: new Date().toISOString()
      }
    ]
  }
  return []
})

watch(selectedParticipants, (participantIds) => {
  const nextValues: Record<string, number | null> = {}
  participantIds.forEach((participantId) => {
    nextValues[participantId] = splitValues.value[participantId] ?? null
  })
  splitValues.value = nextValues
})

onMounted(async () => {
  await groupStore.loadGroup(groupId)

  const defaultParticipantIds = members.value.map((member) => member.user_id)
  selectedParticipants.value = defaultParticipantIds

  if (authStore.userId && defaultParticipantIds.includes(authStore.userId)) {
    payerId.value = authStore.userId
  } else {
    payerId.value = defaultParticipantIds[0] || authStore.userId || ''
  }
})

const toTwoDecimal = (value: number) => Math.round(value * 100) / 100

const getParticipantLabel = (participantId: string) => {
  const member = members.value.find((item) => item.user_id === participantId)
  return member?.user?.display_name || member?.user?.username || participantId
}

const submitForm = async () => {
  error.value = ''

  const participants = selectedParticipants.value
  if (!title.value || amount.value <= 0 || participants.length === 0) {
    error.value = '請填寫標題、正確金額，並至少勾選一位參與者'
    return
  }

  if (!payerId.value) {
    error.value = '請選擇付款人'
    return
  }

  let parsedSplits: TransactionSplitItem[] | undefined

  if (splitType.value !== 'equal') {
    parsedSplits = participants.map((participantId) => {
      const currentValue = splitValues.value[participantId]
      const safeValue = typeof currentValue === 'number' ? currentValue : 0
      if (splitType.value === 'percentage') {
        return {
          user_id: participantId,
          percentage: toTwoDecimal(safeValue)
        }
      }
      return {
        user_id: participantId,
        amount: toTwoDecimal(safeValue)
      }
    })

    const hasInvalidValue = parsedSplits.some((item) => {
      if (splitType.value === 'percentage') {
        return item.percentage === undefined || item.percentage <= 0
      }
      return item.amount === undefined || item.amount <= 0
    })

    if (hasInvalidValue) {
      error.value = '分帳明細需填入大於 0 的數值'
      return
    }

    if (splitType.value === 'percentage') {
      const totalPercentage = parsedSplits.reduce((sum, item) => sum + (item.percentage || 0), 0)
      if (Math.abs(totalPercentage - 100) > 0.01) {
        error.value = '百分比分帳總和必須為 100'
        return
      }
    } else {
      const totalAmount = parsedSplits.reduce((sum, item) => sum + (item.amount || 0), 0)
      if (Math.abs(totalAmount - amount.value) > 0.01) {
        error.value = '金額分帳總和必須等於交易金額'
        return
      }
    }
  }

  const payload: TransactionCreateRequest = {
    group_id: groupId,
    payer_id: payerId.value,
    title: title.value,
    description: description.value,
    amount: amount.value,
    currency: 'TWD',
    split_type: splitType.value,
    participants,
    splits: parsedSplits
  }

  try {
    submitting.value = true
    await createTransaction(payload)
    router.push({ name: 'GroupTransactions', params: { id: groupId } })
  } catch (err: unknown) {
    if (typeof err === 'object' && err !== null) {
      const message = (err as { response?: { data?: { message?: string } } }).response?.data?.message
      error.value = message || '建立交易失敗'
      return
    }
    error.value = '建立交易失敗'
  } finally {
    submitting.value = false
  }
}
</script>
