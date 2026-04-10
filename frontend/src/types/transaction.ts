export type SplitType = 'equal' | 'percentage' | 'amount' | 'custom'

export interface TransactionSplitItem {
  user_id: string
  amount?: number
  percentage?: number
}

export interface TransactionCreateRequest {
  group_id: string
  payer_id: string
  title: string
  description?: string
  amount: number
  currency: string
  split_type: SplitType
  participants: string[]
  splits?: TransactionSplitItem[]
}

export interface TransactionSplitResponse {
  id: string
  transaction_id: string
  user_id: string
  amount: number
  percentage?: number | null
}

export interface TransactionResponse {
  id: string
  group_id: string
  payer_id: string
  title: string
  description?: string | null
  amount: number
  currency: string
  split_type: SplitType
  paid_at: string
  created_at: string
  updated_at?: string | null
  splits: TransactionSplitResponse[]
}

export interface SettlementTransferResponse {
  from_user_id: string
  to_user_id: string
  amount: number
}

export interface SettlementResponse {
  group_id: string
  total_amount: number
  transfers: SettlementTransferResponse[]
}
