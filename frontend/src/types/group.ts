export interface GroupResponse {
  id: string
  name: string
  description?: string | null
  owner_id: string
  is_active: boolean
  created_at: string
  updated_at?: string | null
}

export interface GroupMemberResponse {
  id: string
  group_id: string
  user_id: string
  user?: {
    id: string
    username: string
    email: string
    display_name?: string
    avatar_url?: string
    created_at: string
  } | null
  role: string
  is_active: boolean
  joined_at: string
}

export interface CreateGroupRequest {
  name: string
  description?: string
}

export interface AddGroupMemberRequest {
  user_id: string
  role?: string
}
