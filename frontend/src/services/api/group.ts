import api from '@/services/client'
import type { ApiResponse } from '@/types/api'
import type { GroupResponse, CreateGroupRequest, GroupMemberResponse, AddGroupMemberRequest } from '@/types/group'

function requireData<T>(response: ApiResponse<T>, fallbackMessage: string): T {
  if (response.data !== undefined) {
    return response.data
  }
  throw new Error(fallbackMessage)
}

export async function listGroups() {
  const response = await api.get<ApiResponse<GroupResponse[]>>('/api/v1/groups/')
  return requireData(response.data, '群組列表資料不存在')
}

export async function getGroup(groupId: string) {
  const response = await api.get<ApiResponse<GroupResponse>>(`/api/v1/groups/${groupId}`)
  return requireData(response.data, '群組資料不存在')
}

export async function createGroup(data: CreateGroupRequest) {
  const response = await api.post<ApiResponse<GroupResponse>>('/api/v1/groups/', data)
  return requireData(response.data, '建立群組失敗：資料不存在')
}

export async function deleteGroup(groupId: string) {
  const response = await api.delete<ApiResponse<GroupResponse>>(`/api/v1/groups/${groupId}`)
  return requireData(response.data, '刪除群組失敗：資料不存在')
}

export async function listGroupMembers(groupId: string) {
  const response = await api.get<ApiResponse<GroupMemberResponse[]>>(`/api/v1/groups/${groupId}/members`)
  return requireData(response.data, '群組成員資料不存在')
}

export async function addGroupMember(groupId: string, data: AddGroupMemberRequest) {
  const response = await api.post<ApiResponse<GroupMemberResponse>>(`/api/v1/groups/${groupId}/members`, data)
  return requireData(response.data, '新增成員失敗：資料不存在')
}

export async function removeGroupMember(groupId: string, memberId: string) {
  const response = await api.delete<ApiResponse<GroupMemberResponse>>(`/api/v1/groups/${groupId}/members/${memberId}`)
  return requireData(response.data, '移除成員失敗：資料不存在')
}

export async function updateGroupMember(groupId: string, memberId: string, role: string) {
  const response = await api.patch<ApiResponse<GroupMemberResponse>>(`/api/v1/groups/${groupId}/members/${memberId}`, { role })
  return requireData(response.data, '更新成員失敗：資料不存在')
}
