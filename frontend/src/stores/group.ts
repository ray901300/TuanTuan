import { defineStore } from 'pinia'
import { ref } from 'vue'
import type { GroupResponse, GroupMemberResponse, CreateGroupRequest } from '@/types/group'
import * as groupApi from '@/services/api/group'

function getErrorMessage(err: unknown, fallback: string): string {
  if (typeof err === 'object' && err !== null) {
    const data = (err as { response?: { data?: { message?: string; detail?: unknown } } }).response?.data
    if (typeof data?.detail === 'string') {
      return data.detail
    }
    if (Array.isArray(data?.detail) && data.detail.length > 0) {
      return (data.detail[0] as { msg?: string })?.msg || fallback
    }
    if (data?.message) {
      return data.message
    }
  }
  return fallback
}

export const useGroupStore = defineStore('group', () => {
  const groups = ref<GroupResponse[]>([])
  const selectedGroup = ref<GroupResponse | null>(null)
  const members = ref<GroupMemberResponse[]>([])
  const loading = ref(false)
  const error = ref<string | null>(null)

  const loadGroups = async () => {
    loading.value = true
    error.value = null
    try {
      groups.value = await groupApi.listGroups()
    } catch (err: unknown) {
      error.value = getErrorMessage(err, '無法載入群組列表')
    } finally {
      loading.value = false
    }
  }

  const loadGroup = async (groupId: string) => {
    loading.value = true
    error.value = null
    try {
      selectedGroup.value = await groupApi.getGroup(groupId)
      members.value = await groupApi.listGroupMembers(groupId)
    } catch (err: unknown) {
      error.value = getErrorMessage(err, '無法載入群組資訊')
    } finally {
      loading.value = false
    }
  }

  const createGroup = async (payload: CreateGroupRequest) => {
    loading.value = true
    error.value = null
    try {
      const group = await groupApi.createGroup(payload)
      groups.value.unshift(group)
      return group
    } catch (err: unknown) {
      error.value = getErrorMessage(err, '建立群組失敗')
      throw err
    } finally {
      loading.value = false
    }
  }

  const deleteGroup = async (groupId: string) => {
    loading.value = true
    error.value = null
    try {
      const deletedGroup = await groupApi.deleteGroup(groupId)
      groups.value = groups.value.filter((item: GroupResponse) => item.id !== groupId)
      if (selectedGroup.value?.id === groupId) {
        selectedGroup.value = null
        members.value = []
      }
      return deletedGroup
    } catch (err: unknown) {
      error.value = getErrorMessage(err, '刪除群組失敗')
      throw err
    } finally {
      loading.value = false
    }
  }

  const addMember = async (groupId: string, userId: string, role = 'member') => {
    loading.value = true
    error.value = null
    try {
      const member = await groupApi.addGroupMember(groupId, { user_id: userId, role })
      members.value.push(member)
      return member
    } catch (err: unknown) {
      error.value = getErrorMessage(err, '新增成員失敗')
      throw err
    } finally {
      loading.value = false
    }
  }

  const removeMember = async (groupId: string, memberId: string) => {
    loading.value = true
    error.value = null
    try {
      const member = await groupApi.removeGroupMember(groupId, memberId)
      members.value = members.value.filter((item: GroupMemberResponse) => item.id !== memberId)
      return member
    } catch (err: unknown) {
      error.value = getErrorMessage(err, '移除成員失敗')
      throw err
    } finally {
      loading.value = false
    }
  }

  const updateMemberRole = async (groupId: string, memberId: string, role: string) => {
    loading.value = true
    error.value = null
    try {
      const member = await groupApi.updateGroupMember(groupId, memberId, role)
      members.value = members.value.map((item: GroupMemberResponse) => (item.id === memberId ? member : item))
      return member
    } catch (err: unknown) {
      error.value = getErrorMessage(err, '更新角色失敗')
      throw err
    } finally {
      loading.value = false
    }
  }

  return {
    groups,
    selectedGroup,
    members,
    loading,
    error,
    loadGroups,
    loadGroup,
    createGroup,
    deleteGroup,
    addMember,
    removeMember,
    updateMemberRole
  }
})
