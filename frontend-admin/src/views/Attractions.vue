<template>
  <div class="attractions-page">
    <!-- 工具栏 -->
    <div class="toolbar">
      <div class="toolbar-left">
        <div class="search-box">
          <Search class="search-icon" />
          <input 
            v-model="searchKeyword" 
            type="text" 
            placeholder="搜索景点名称..."
            class="search-input"
            @keyup.enter="handleSearch"
          />
        </div>
        <select v-model="filterCategory" class="filter-select" @change="fetchAttractions">
          <option value="">全部分类</option>
          <option v-for="cat in categories" :key="cat.id" :value="cat.id">
            {{ cat.name }}
          </option>
        </select>
      </div>
      <button class="btn btn-primary" @click="openModal()">
        <Plus class="w-4 h-4" />
        <span>添加景点</span>
      </button>
    </div>
    
    <!-- 表格 -->
    <div class="card">
      <Table :columns="columns" :data="attractions" :loading="loading">
        <template #cover_image="{ row }">
          <img 
            :src="row.cover_image || defaultPlaceholder" 
            :alt="row.name" 
            class="table-image"
            @error="handleImageError"
          />
        </template>
        <template #name="{ row }">
          <div class="name-cell">
            <span class="name">{{ row.name }}</span>
            <span class="location">{{ row.province }} · {{ row.city }}</span>
          </div>
        </template>
        <template #category_id="{ row }">
          <span class="category-badge">
            {{ getCategoryName(row.category_id) }}
          </span>
        </template>
        <template #rating="{ row }">
          <div class="rating-cell">
            <Star class="w-4 h-4 text-amber-400 fill-amber-400" />
            <span>{{ row.rating }}</span>
          </div>
        </template>
        <template #status="{ row }">
          <span :class="['status-badge', row.status === 1 ? 'active' : 'inactive']">
            {{ row.status === 1 ? '上架' : '下架' }}
          </span>
        </template>
        <template #actions="{ row }">
          <div class="action-buttons">
            <button class="action-btn edit" @click="openModal(row)">
              <Edit2 class="w-4 h-4" />
            </button>
            <button class="action-btn delete" @click="handleDelete(row)">
              <Trash2 class="w-4 h-4" />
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
    
    <!-- 编辑弹窗 -->
    <Modal v-model="showModal" :title="isEdit ? '编辑景点' : '添加景点'" size="lg">
      <form @submit.prevent="handleSubmit" class="form">
        <div class="form-grid">
          <div class="form-group">
            <label class="form-label">景点名称 *</label>
            <input v-model="formData.name" type="text" class="form-control" required />
          </div>
          <div class="form-group">
            <label class="form-label">分类 *</label>
            <select v-model="formData.category_id" class="form-control" required>
              <option value="">请选择分类</option>
              <option v-for="cat in categories" :key="cat.id" :value="cat.id">
                {{ cat.name }}
              </option>
            </select>
          </div>
          <div class="form-group">
            <label class="form-label">省份 *</label>
            <input v-model="formData.province" type="text" class="form-control" required />
          </div>
          <div class="form-group">
            <label class="form-label">城市 *</label>
            <input v-model="formData.city" type="text" class="form-control" required />
          </div>
          <div class="form-group col-span-2">
            <label class="form-label">详细地址</label>
            <input v-model="formData.address" type="text" class="form-control" />
          </div>
          <div class="form-group col-span-2">
            <label class="form-label">封面图片URL</label>
            <input v-model="formData.cover_image" type="text" class="form-control" />
          </div>
          <div class="form-group col-span-2">
            <label class="form-label">景点描述</label>
            <textarea v-model="formData.description" class="form-control" rows="3"></textarea>
          </div>
          <div class="form-group">
            <label class="form-label">评分</label>
            <input v-model="formData.rating" type="number" step="0.1" min="0" max="5" class="form-control" />
          </div>
          <div class="form-group">
            <label class="form-label">门票价格</label>
            <input v-model="formData.price" type="number" min="0" class="form-control" />
          </div>
          <div class="form-group">
            <label class="form-label">开放时间</label>
            <input v-model="formData.open_time" type="text" class="form-control" placeholder="例: 08:00-18:00" />
          </div>
          <div class="form-group">
            <label class="form-label">状态</label>
            <select v-model="formData.status" class="form-control">
              <option :value="1">上架</option>
              <option :value="0">下架</option>
            </select>
          </div>
        </div>
      </form>
      <template #footer>
        <button type="button" class="btn btn-secondary" @click="showModal = false">取消</button>
        <button type="button" class="btn btn-primary" @click="handleSubmit" :disabled="submitting">
          {{ submitting ? '保存中...' : '保存' }}
        </button>
      </template>
    </Modal>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { Search, Plus, Star, Edit2, Trash2 } from 'lucide-vue-next'
import Table from '@/components/ui/Table.vue'
import Pagination from '@/components/ui/Pagination.vue'
import Modal from '@/components/ui/Modal.vue'
import { attractionApi, categoryApi } from '@/api'
import { useToastStore } from '@/stores/toast'

const toastStore = useToastStore()

const columns = [
  { key: 'cover_image', title: '封面', width: '80px' },
  { key: 'name', title: '名称' },
  { key: 'category_id', title: '分类', width: '100px' },
  { key: 'rating', title: '评分', width: '80px' },
  { key: 'view_count', title: '浏览量', width: '80px' },
  { key: 'status', title: '状态', width: '80px' },
  { key: 'actions', title: '操作', width: '100px' }
]

const attractions = ref([])
const categories = ref([])
const loading = ref(false)
const total = ref(0)
const currentPage = ref(1)
const pageSize = ref(10)
const searchKeyword = ref('')
const filterCategory = ref('')

const showModal = ref(false)
const isEdit = ref(false)
const submitting = ref(false)
const editId = ref(null)

const initialFormData = {
  name: '',
  category_id: '',
  province: '',
  city: '',
  address: '',
  cover_image: '',
  description: '',
  rating: 4.5,
  price: 0,
  open_time: '',
  status: 1
}
const formData = reactive({ ...initialFormData })

const fetchCategories = async () => {
  try {
    const res = await categoryApi.getList()
    categories.value = res.data || []
  } catch (error) {
    console.error(error)
  }
}

const fetchAttractions = async () => {
  loading.value = true
  try {
    const params = {
      page: currentPage.value,
      per_page: pageSize.value
    }
    if (searchKeyword.value?.trim()) params.keyword = searchKeyword.value.trim()
    if (filterCategory.value) params.category_id = filterCategory.value
    const res = await attractionApi.getList(params)
    attractions.value = res.data?.items || []
    total.value = res.data?.total || 0
  } catch (error) {
    console.error(error)
  } finally {
    loading.value = false
  }
}

const getCategoryName = (id) => {
  const cat = categories.value.find(c => c.id === id)
  return cat?.name || '-'
}

const handleSearch = () => {
  currentPage.value = 1
  fetchAttractions()
}

const handlePageChange = (page) => {
  currentPage.value = page
  fetchAttractions()
}

const openModal = (row = null) => {
  if (row) {
    isEdit.value = true
    editId.value = row.id
    Object.assign(formData, {
      name: row.name,
      category_id: row.category_id,
      province: row.province,
      city: row.city,
      address: row.address || '',
      cover_image: row.cover_image || '',
      description: row.description || '',
      rating: row.rating,
      price: row.price,
      open_time: row.open_time || '',
      status: row.status
    })
  } else {
    isEdit.value = false
    editId.value = null
    Object.assign(formData, initialFormData)
  }
  showModal.value = true
}

const handleSubmit = async () => {
  if (!formData.name || !formData.category_id || !formData.province || !formData.city) {
    toastStore.warning('请填写必填项')
    return
  }
  
  submitting.value = true
  try {
    if (isEdit.value) {
      await attractionApi.update(editId.value, formData)
      toastStore.success('更新成功')
    } else {
      await attractionApi.create(formData)
      toastStore.success('添加成功')
    }
    showModal.value = false
    fetchAttractions()
  } catch (error) {
    toastStore.error(error.message || '操作失败')
  } finally {
    submitting.value = false
  }
}

const handleDelete = async (row) => {
  if (!confirm(`确定要删除景点"${row.name}"吗？`)) return
  
  try {
    await attractionApi.delete(row.id)
    toastStore.success('删除成功')
    fetchAttractions()
  } catch (error) {
    toastStore.error(error.message || '删除失败')
  }
}

const defaultPlaceholder = 'data:image/svg+xml,%3Csvg xmlns="http://www.w3.org/2000/svg" width="80" height="60" viewBox="0 0 80 60"%3E%3Crect fill="%23e5e7eb" width="80" height="60"/%3E%3Ctext x="50%25" y="50%25" dominant-baseline="middle" text-anchor="middle" fill="%239ca3af" font-size="12"%3E暂无图片%3C/text%3E%3C/svg%3E'

const handleImageError = (e) => {
  e.target.onerror = null
  e.target.src = defaultPlaceholder
}

onMounted(() => {
  fetchCategories()
  fetchAttractions()
})
</script>

<style scoped>
.attractions-page {
  @apply space-y-4;
}

.toolbar {
  @apply flex items-center justify-between;
}

.toolbar-left {
  @apply flex items-center gap-4;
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

.filter-select {
  @apply px-4 py-2 rounded-lg border border-gray-200 bg-white;
  @apply focus:outline-none focus:border-primary-500;
}

.table-image {
  @apply w-16 h-12 object-cover rounded-lg;
}

.name-cell {
  @apply flex flex-col;
}

.name {
  @apply font-medium text-gray-800;
}

.location {
  @apply text-xs text-gray-400;
}

.category-badge {
  @apply inline-block px-2 py-1 text-xs font-medium rounded-full;
  @apply bg-primary-50 text-primary-600;
}

.rating-cell {
  @apply flex items-center gap-1;
}

.status-badge {
  @apply inline-block px-2 py-1 text-xs font-medium rounded-full;
}

.status-badge.active {
  @apply bg-green-50 text-green-600;
}

.status-badge.inactive {
  @apply bg-gray-100 text-gray-500;
}

.action-buttons {
  @apply flex items-center gap-2;
}

.action-btn {
  @apply p-1.5 rounded-lg transition-colors;
}

.action-btn.edit {
  @apply text-gray-400 hover:text-primary-500 hover:bg-primary-50;
}

.action-btn.delete {
  @apply text-gray-400 hover:text-red-500 hover:bg-red-50;
}

.form-grid {
  @apply grid grid-cols-2 gap-4;
}

.form-group {
  @apply space-y-1;
}

.form-label {
  display: block;
  font-size: 0.875rem;
  font-weight: 500;
  color: #374151;
  margin-bottom: 0.25rem;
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
</style>
