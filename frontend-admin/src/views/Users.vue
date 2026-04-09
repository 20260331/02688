<template>
  <div class="users-page">
    <!-- 工具栏 -->
    <div class="toolbar">
      <div class="search-box">
        <Search class="search-icon" />
        <input 
          v-model="searchKeyword" 
          type="text" 
          placeholder="搜索用户名..."
          class="search-input"
          @keyup.enter="handleSearch"
        />
      </div>
    </div>
    
    <!-- 表格 -->
    <div class="card">
      <Table :columns="columns" :data="users" :loading="loading">
        <template #avatar="{ row }">
          <div class="user-avatar">
            {{ row.username?.charAt(0).toUpperCase() }}
          </div>
        </template>
        <template #username="{ row }">
          <div class="user-cell">
            <span class="username">{{ row.username }}</span>
            <span class="email">{{ row.email || '-' }}</span>
          </div>
        </template>
        <template #role="{ row }">
          <span :class="['role-badge', row.role === 1 ? 'admin' : 'user']">
            {{ row.role === 1 ? '管理员' : '普通用户' }}
          </span>
        </template>
        <template #status="{ row }">
          <span :class="['status-badge', row.status === 1 ? 'active' : 'inactive']">
            {{ row.status === 1 ? '正常' : '禁用' }}
          </span>
        </template>
        <template #created_at="{ row }">
          {{ formatDate(row.created_at) }}
        </template>
        <template #actions="{ row }">
          <div class="action-buttons">
            <button 
              v-if="row.role !== 1"
              :class="['action-btn', row.status === 1 ? 'danger' : 'success']"
              @click="toggleStatus(row)"
            >
              <UserX v-if="row.status === 1" class="w-4 h-4" />
              <UserCheck v-else class="w-4 h-4" />
            </button>
          </div>
        </template>
      </Table>
      
      <Pagination 
        :total="total" 
        :current-page="currentPage" 
        :page-size="pageSize"
        @change="handlePageChange"
      />
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { Search, UserCheck, UserX } from 'lucide-vue-next'
import Table from '@/components/ui/Table.vue'
import Pagination from '@/components/ui/Pagination.vue'
import { adminApi } from '@/api'
import { useToastStore } from '@/stores/toast'

const toastStore = useToastStore()

const columns = [
  { key: 'avatar', title: '头像', width: '60px' },
  { key: 'username', title: '用户信息' },
  { key: 'role', title: '角色', width: '100px' },
  { key: 'status', title: '状态', width: '80px' },
  { key: 'created_at', title: '注册时间', width: '160px' },
  { key: 'actions', title: '操作', width: '80px' }
]

const users = ref([])
const loading = ref(false)
const total = ref(0)
const currentPage = ref(1)
const pageSize = ref(10)
const searchKeyword = ref('')

const fetchUsers = async () => {
  loading.value = true
  try {
    const res = await adminApi.getUsers({
      page: currentPage.value,
      per_page: pageSize.value,
      keyword: searchKeyword.value || undefined
    })
    users.value = res.data?.items || []
    total.value = res.data?.total || 0
  } catch (error) {
    console.error(error)
  } finally {
    loading.value = false
  }
}

const handleSearch = () => {
  currentPage.value = 1
  fetchUsers()
}

const handlePageChange = (page) => {
  currentPage.value = page
  fetchUsers()
}

const toggleStatus = async (row) => {
  const newStatus = row.status === 1 ? 0 : 1
  const action = newStatus === 0 ? '禁用' : '启用'
  
  if (!confirm(`确定要${action}用户"${row.username}"吗？`)) return
  
  try {
    await adminApi.updateUserStatus(row.id, newStatus)
    toastStore.success(`${action}成功`)
    fetchUsers()
  } catch (error) {
    toastStore.error(error.message || '操作失败')
  }
}

const formatDate = (dateStr) => {
  if (!dateStr) return '-'
  const date = new Date(dateStr)
  return date.toLocaleString('zh-CN', {
    year: 'numeric',
    month: '2-digit',
    day: '2-digit',
    hour: '2-digit',
    minute: '2-digit'
  })
}

onMounted(fetchUsers)
</script>

<style scoped>
.users-page {
  @apply space-y-4;
}

.toolbar {
  @apply flex items-center;
}

.search-box {
  @apply relative;
}

.search-icon {
  @apply absolute left-3 top-1/2 -translate-y-1/2 w-5 h-5 text-gray-400;
}

.search-input {
  @apply pl-10 pr-4 py-2 w-64 rounded-lg border border-gray-200 bg-white;
  @apply focus:outline-none focus:border-primary-500 focus:ring-2 focus:ring-primary-500/20;
}

.user-avatar {
  @apply w-10 h-10 rounded-full bg-primary-500 text-white;
  @apply flex items-center justify-center font-semibold;
}

.user-cell {
  @apply flex flex-col;
}

.username {
  @apply font-medium text-gray-800;
}

.email {
  @apply text-xs text-gray-400;
}

.role-badge {
  @apply inline-block px-2 py-1 text-xs font-medium rounded-full;
}

.role-badge.admin {
  @apply bg-purple-50 text-purple-600;
}

.role-badge.user {
  @apply bg-gray-100 text-gray-600;
}

.status-badge {
  @apply inline-block px-2 py-1 text-xs font-medium rounded-full;
}

.status-badge.active {
  @apply bg-green-50 text-green-600;
}

.status-badge.inactive {
  @apply bg-red-50 text-red-600;
}

.action-buttons {
  @apply flex items-center gap-2;
}

.action-btn {
  @apply p-1.5 rounded-lg transition-colors;
}

.action-btn.danger {
  @apply text-gray-400 hover:text-red-500 hover:bg-red-50;
}

.action-btn.success {
  @apply text-gray-400 hover:text-green-500 hover:bg-green-50;
}
</style>
