<template>
  <div class="crawler-page">
    <!-- 爬取控制 -->
    <div class="control-section">
      <div class="card control-card">
        <div class="control-header">
          <div class="control-icon">
            <Download class="w-8 h-8" />
          </div>
          <div class="control-info">
            <h3 class="control-title">数据爬取</h3>
            <p class="control-desc">从数据源抓取景点信息并导入数据库</p>
          </div>
        </div>
        
        <div class="control-form">
          <div class="form-group">
            <label class="form-label">数据源</label>
            <select v-model="source" class="form-control">
              <option value="demo">演示数据</option>
              <option value="api">JSON API（真实 HTTP）</option>
              <option value="mafengwo">马蜂窝（模拟）</option>
              <option value="ctrip">携程（模拟）</option>
            </select>
          </div>
          
          <button 
            class="btn btn-primary btn-lg" 
            @click="startCrawler"
            :disabled="crawling"
          >
            <Loader2 v-if="crawling" class="w-5 h-5 animate-spin" />
            <Play v-else class="w-5 h-5" />
            <span>{{ crawling ? '爬取中...' : '开始爬取' }}</span>
          </button>
        </div>
        
        <!-- 爬取进度 -->
        <div v-if="currentTask" class="progress-section">
          <div class="progress-header">
            <span class="progress-label">爬取进度</span>
            <span :class="['status-badge', currentTask.status]">
              {{ getStatusText(currentTask.status) }}
            </span>
          </div>
          <div class="progress-bar">
            <div 
              class="progress-fill" 
              :style="{ width: progressPercent + '%' }"
            ></div>
          </div>
          <div class="progress-stats">
            <span>成功: {{ currentTask.success_count || 0 }}</span>
            <span>失败: {{ currentTask.fail_count || 0 }}</span>
          </div>
        </div>
      </div>
    </div>
    
    <!-- 任务历史 -->
    <div class="history-section">
      <h3 class="section-title">爬取历史</h3>
      <div class="card">
        <Table :columns="columns" :data="tasks" :loading="loading">
          <template #source="{ row }">
            <span class="source-badge">{{ getSourceName(row.source) }}</span>
          </template>
          <template #status="{ row }">
            <span :class="['status-badge', row.status]">
              {{ getStatusText(row.status) }}
            </span>
          </template>
          <template #counts="{ row }">
            <span class="text-green-600">{{ row.success_count || 0 }}</span>
            /
            <span class="text-red-500">{{ row.fail_count || 0 }}</span>
          </template>
          <template #created_at="{ row }">
            {{ formatDate(row.created_at) }}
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
  </div>
</template>

<script setup>
import { ref, computed, onMounted, onUnmounted } from 'vue'
import { Download, Play, Loader2 } from 'lucide-vue-next'
import Table from '@/components/ui/Table.vue'
import Pagination from '@/components/ui/Pagination.vue'
import { adminApi } from '@/api'
import { useToastStore } from '@/stores/toast'

const toastStore = useToastStore()

const columns = [
  { key: 'source', title: '数据源', width: '120px' },
  { key: 'status', title: '状态', width: '100px' },
  { key: 'counts', title: '成功/失败', width: '100px' },
  { key: 'created_at', title: '开始时间', width: '180px' }
]

const source = ref('demo')
const crawling = ref(false)
const currentTask = ref(null)
const tasks = ref([])
const loading = ref(false)
const total = ref(0)
const currentPage = ref(1)
const pageSize = ref(10)

let pollInterval = null

const progressPercent = computed(() => {
  if (!currentTask.value) return 0
  if (currentTask.value.status === 'completed') return 100
  if (currentTask.value.status === 'failed') return 100
  // 模拟进度
  const total = (currentTask.value.success_count || 0) + (currentTask.value.fail_count || 0)
  return Math.min(total * 10, 90)
})

const fetchTasks = async () => {
  loading.value = true
  try {
    const res = await adminApi.getCrawlerTasks({
      page: currentPage.value,
      per_page: pageSize.value
    })
    tasks.value = res.data?.items || []
    total.value = res.data?.total || 0
  } catch (error) {
    console.error(error)
  } finally {
    loading.value = false
  }
}

const checkStatus = async () => {
  try {
    const res = await adminApi.getCrawlerStatus()
    if (res.data) {
      currentTask.value = res.data
      if (res.data.status === 'completed') {
        crawling.value = false
        stopPolling()
        toastStore.success('爬取完成')
        fetchTasks()
      } else if (res.data.status === 'failed') {
        crawling.value = false
        stopPolling()
        toastStore.error('爬取失败: ' + (res.data.error_message || '未知错误'))
        fetchTasks()
      }
    }
  } catch (error) {
    console.error(error)
  }
}

const startCrawler = async () => {
  crawling.value = true
  currentTask.value = null
  
  try {
    await adminApi.startCrawler({ source: source.value })
    toastStore.info('爬取任务已启动')
    startPolling()
  } catch (error) {
    crawling.value = false
    toastStore.error(error.message || '启动失败')
  }
}

const startPolling = () => {
  stopPolling()
  pollInterval = setInterval(checkStatus, 2000)
}

const stopPolling = () => {
  if (pollInterval) {
    clearInterval(pollInterval)
    pollInterval = null
  }
}

const handlePageChange = (page) => {
  currentPage.value = page
  fetchTasks()
}

const getSourceName = (src) => {
  const names = {
    demo: '演示数据',
    api: 'JSON API',
    mafengwo: '马蜂窝',
    ctrip: '携程'
  }
  return names[src] || src
}

const getStatusText = (status) => {
  const texts = {
    pending: '等待中',
    running: '运行中',
    completed: '已完成',
    failed: '失败'
  }
  return texts[status] || status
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

onMounted(() => {
  fetchTasks()
  checkStatus()
})

onUnmounted(stopPolling)
</script>

<style scoped>
.crawler-page {
  @apply space-y-6;
}

.control-card {
  @apply p-6;
}

.control-header {
  @apply flex items-center gap-4 mb-6;
}

.control-icon {
  @apply w-16 h-16 rounded-2xl bg-primary-50 text-primary-500;
  @apply flex items-center justify-center;
}

.control-title {
  @apply text-xl font-bold text-gray-800;
}

.control-desc {
  @apply text-gray-500;
}

.control-form {
  @apply flex items-end gap-4;
}

.control-form .form-group {
  @apply flex-1;
}

.form-label {
  display: block;
  font-size: 0.875rem;
  font-weight: 500;
  color: #374151;
  margin-bottom: 0.5rem;
}

.form-control {
  width: 100%;
  padding: 0.625rem 1rem;
  border-radius: 0.5rem;
  border: 1px solid #e5e7eb;
  background-color: white;
  transition: all 0.2s;
}

.form-control:focus {
  outline: none;
  border-color: #3B82F6;
  box-shadow: 0 0 0 2px rgba(59, 130, 246, 0.2);
}

.btn-lg {
  @apply px-6 py-3;
}

.progress-section {
  @apply mt-6 pt-6 border-t border-gray-100;
}

.progress-header {
  @apply flex items-center justify-between mb-2;
}

.progress-label {
  @apply text-sm font-medium text-gray-700;
}

.progress-bar {
  @apply h-2 bg-gray-100 rounded-full overflow-hidden;
}

.progress-fill {
  @apply h-full bg-primary-500 rounded-full transition-all duration-500;
}

.progress-stats {
  @apply flex gap-4 mt-2 text-sm text-gray-500;
}

.section-title {
  @apply text-lg font-semibold text-gray-800 mb-4;
}

.source-badge {
  @apply inline-block px-2 py-1 text-xs font-medium rounded-full;
  @apply bg-gray-100 text-gray-600;
}

.status-badge {
  @apply inline-block px-2 py-1 text-xs font-medium rounded-full;
}

.status-badge.pending {
  @apply bg-gray-100 text-gray-600;
}

.status-badge.running {
  @apply bg-blue-50 text-blue-600;
}

.status-badge.completed {
  @apply bg-green-50 text-green-600;
}

.status-badge.failed {
  @apply bg-red-50 text-red-600;
}
</style>
