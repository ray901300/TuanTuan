import api from '@/services/client'
import type { ApiResponse } from '@/types/api'
import type { LoginRequest, RegisterRequest, UserResponse } from '@/types/auth'

export async function login(data: LoginRequest) {
  const response = await api.post<ApiResponse<any>>('/api/v1/auth/login', data)
  return response.data.data
}

export async function register(data: RegisterRequest) {
  const response = await api.post<ApiResponse<any>>('/api/v1/auth/register', data)
  return response.data.data
}

export async function logout() {
  localStorage.removeItem('access_token')
  localStorage.removeItem('user')
}

export function getCurrentUser(): UserResponse | null {
  const user = localStorage.getItem('user')
  return user ? JSON.parse(user) : null
}

export function getAccessToken(): string | null {
  return localStorage.getItem('access_token')
}

export function setAccessToken(token: string) {
  localStorage.setItem('access_token', token)
}

export function setUser(user: UserResponse) {
  localStorage.setItem('user', JSON.stringify(user))
}

export function isAuthenticated(): boolean {
  return !!getAccessToken()
}
