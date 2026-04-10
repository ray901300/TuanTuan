export interface ApiResponse<T> {
  code: number
  message: string
  data?: T
  timestamp?: string
}

export interface PaginatedResponse<T> {
  items: T[]
  total: number
  page: number
  page_size: number
  total_pages: number
}

export interface ErrorResponse {
  code: number
  message: string
  errors?: Array<{
    field: string
    message: string
  }>
  timestamp: string
}
