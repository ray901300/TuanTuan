import { defineStore } from 'pinia'
import { ref } from 'vue'
import type { TransactionResponse, TransactionCreateRequest, SettlementResponse } from '@/types/transaction'
import * as transactionApi from '@/services/api/transaction'

function getErrorMessage(err: unknown, fallback: string): string {
  if (typeof err === 'object' && err !== null) {
    const maybeResponse = (err as { response?: { data?: { message?: string } } }).response
    if (maybeResponse?.data?.message) {
      return maybeResponse.data.message
    }
  }
  return fallback
}

export const useTransactionStore = defineStore('transaction', () => {
  const transactions = ref<TransactionResponse[]>([])
  const settlement = ref<SettlementResponse | null>(null)
  const loading = ref(false)
  const error = ref<string | null>(null)

  const loadTransactions = async (groupId: string) => {
    loading.value = true
    error.value = null
    try {
      transactions.value = await transactionApi.listGroupTransactions(groupId)
    } catch (err: unknown) {
      error.value = getErrorMessage(err, '載入交易失敗')
    } finally {
      loading.value = false
    }
  }

  const createTransaction = async (payload: TransactionCreateRequest) => {
    loading.value = true
    error.value = null
    try {
      const tx = await transactionApi.createTransaction(payload)
      transactions.value.unshift(tx)
      return tx
    } catch (err: unknown) {
      error.value = getErrorMessage(err, '建立交易失敗')
      throw err
    } finally {
      loading.value = false
    }
  }

  const getTransaction = async (transactionId: string) => {
    loading.value = true
    error.value = null
    try {
      const transaction = await transactionApi.getTransaction(transactionId)
      return transaction
    } catch (err: unknown) {
      error.value = getErrorMessage(err, '載入交易失敗')
      throw err
    } finally {
      loading.value = false
    }
  }

  const loadSettlement = async (groupId: string) => {
    loading.value = true
    error.value = null
    try {
      settlement.value = await transactionApi.getGroupSettlement(groupId)
    } catch (err: unknown) {
      error.value = getErrorMessage(err, '載入結算資訊失敗')
    } finally {
      loading.value = false
    }
  }

  return {
    transactions,
    settlement,
    loading,
    error,
    loadTransactions,
    createTransaction,
    loadSettlement,
    getTransaction
  }
})
