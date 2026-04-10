import api from '@/services/client'
import type { ApiResponse } from '@/types/api'
import type { TransactionCreateRequest, TransactionResponse, SettlementResponse } from '@/types/transaction'

function requireData<T>(response: ApiResponse<T>, fallbackMessage: string): T {
  if (response.data !== undefined) {
    return response.data
  }
  throw new Error(fallbackMessage)
}

export async function listGroupTransactions(groupId: string) {
  const response = await api.get<ApiResponse<TransactionResponse[]>>(`/api/v1/transactions/group/${groupId}`)
  return requireData(response.data, '交易列表資料不存在')
}

export async function createTransaction(data: TransactionCreateRequest) {
  const response = await api.post<ApiResponse<TransactionResponse>>('/api/v1/transactions', data)
  return requireData(response.data, '建立交易失敗：資料不存在')
}

export async function getTransaction(transactionId: string) {
  const response = await api.get<ApiResponse<TransactionResponse>>(`/api/v1/transactions/${transactionId}`)
  return requireData(response.data, '交易資料不存在')
}

export async function getGroupSettlement(groupId: string) {
  const response = await api.get<ApiResponse<SettlementResponse>>(`/api/v1/settlements/group/${groupId}`)
  return requireData(response.data, '結算資料不存在')
}
