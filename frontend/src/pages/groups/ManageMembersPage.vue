<template>
  <div class="space-y-6">
    <div class="flex flex-col gap-4 md:flex-row md:items-center md:justify-between">
      <div>
        <h1 class="text-3xl font-bold">管理成員</h1>
        <p class="text-slate-500">新增或移除群組成員</p>
      </div>
      <div class="flex gap-3">
        <RouterLink :to="`/app/split/groups/${groupId}`" class="rounded-lg bg-slate-100 px-4 py-2 text-slate-700 hover:bg-slate-200">返回群組詳細</RouterLink>
      </div>
    </div>

    <div v-if="error" class="text-red-600">{{ error }}</div>
    <div v-if="loading" class="text-slate-500">載入中...</div>
    <div v-if="feedback" class="rounded-lg border border-emerald-200 bg-emerald-50 px-4 py-3 text-emerald-700">{{ feedback }}</div>

    <section class="rounded-2xl bg-white p-6 shadow-sm">
      <h2 class="text-xl font-semibold mb-4">新增成員</h2>
      <form @submit.prevent="submitAddMember" class="grid gap-4 md:grid-cols-3">
        <input v-model="newUserId" type="text" placeholder="成員 User ID 或帳號" class="rounded-xl border border-slate-300 px-4 py-3" />
        <select v-model="newRole" class="rounded-xl border border-slate-300 px-4 py-3">
          <option value="member">成員</option>
          <option value="admin">管理者</option>
        </select>
        <button type="submit" class="rounded-xl bg-blue-600 px-4 py-3 text-white hover:bg-blue-700">新增成員</button>
      </form>
      <p class="mt-2 text-sm text-slate-500">可輸入對方的用戶 ID 或登入帳號（username）。</p>
    </section>

    <section class="rounded-2xl bg-white p-6 shadow-sm">
      <h2 class="text-xl font-semibold mb-4">現有成員</h2>
      <div v-if="members.length === 0" class="text-slate-500">目前無成員資料。</div>
      <ul class="space-y-3">
        <li v-for="member in members" :key="member.id" class="rounded-xl border border-slate-200 p-4">
          <div class="flex flex-col gap-3 md:flex-row md:items-center md:justify-between">
            <div>
              <p class="font-medium">{{ member.user?.display_name || member.user?.username || member.user_id }}</p>
              <p class="text-sm text-slate-500">帳號：{{ member.user?.username || '-' }}</p>
              <p class="text-sm text-slate-500">Email：{{ member.user?.email || '-' }}</p>
              <p class="text-sm text-slate-500">成員 ID：{{ member.user_id }}</p>
              <p class="text-sm text-slate-500">角色：{{ member.role }}</p>
            </div>
            <div class="flex flex-wrap gap-2">
              <select
                v-model="roleDrafts[member.id]"
                class="rounded-xl border border-slate-300 px-3 py-2 text-sm"
              >
                <option value="member">成員</option>
                <option value="admin">管理者</option>
              </select>
              <button
                type="button"
                class="rounded-xl bg-amber-500 px-4 py-2 text-white hover:bg-amber-600"
                @click="saveRole(member.id)"
              >
                更新角色
              </button>
              <button @click="removeMember(member.id)" type="button" class="rounded-xl bg-red-600 px-4 py-2 text-white hover:bg-red-700">移除</button>
            </div>
          </div>
        </li>
      </ul>
    </section>
  </div>
</template>

<script setup lang="ts">
import { onMounted, ref } from 'vue'
import { storeToRefs } from 'pinia'
import { useRoute } from 'vue-router'
import { useGroupStore } from '@/stores/group'
import { RouterLink } from 'vue-router'

const route = useRoute()
const groupId = route.params.id as string
const groupStore = useGroupStore()
const { members, loading, error } = storeToRefs(groupStore)
const { loadGroup, addMember, removeMember: removeMemberFromStore, updateMemberRole } = groupStore
const newUserId = ref('')
const newRole = ref('member')
const roleDrafts = ref<Record<string, string>>({})
const feedback = ref('')

const syncRoleDrafts = () => {
  roleDrafts.value = members.value.reduce((accumulator, member) => {
    accumulator[member.id] = member.role
    return accumulator
  }, {} as Record<string, string>)
}

onMounted(() => {
  if (groupId) {
    loadGroup(groupId).then(syncRoleDrafts)
  }
})

const submitAddMember = async () => {
  feedback.value = ''
  if (!newUserId.value) {
    return
  }
  try {
    await addMember(groupId, newUserId.value, newRole.value)
    newUserId.value = ''
    newRole.value = 'member'
    syncRoleDrafts()
    feedback.value = '新增成員成功'
  } catch (err) {
    feedback.value = ''
  }
}

const removeMember = async (memberId: string) => {
  feedback.value = ''
  await removeMemberFromStore(groupId, memberId)
  syncRoleDrafts()
  feedback.value = '移除成員成功'
}

const saveRole = async (memberId: string) => {
  feedback.value = ''
  const targetRole = roleDrafts.value[memberId]
  if (!targetRole) {
    return
  }

  await updateMemberRole(groupId, memberId, targetRole)
  syncRoleDrafts()
  feedback.value = '更新角色成功'
}
</script>
