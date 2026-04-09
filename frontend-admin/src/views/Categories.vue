<template>
  <div class="categories-page">
    <!-- 工具栏 -->
    <div class="toolbar">
      <p class="toolbar-info">共 {{ categories.length }} 个分类</p>
      <button class="btn btn-primary" @click="openModal()">
        <Plus class="w-4 h-4" />
        <span>添加分类</span>
      </button>
    </div>
    
    <!-- 分类列表 -->
    <div class="categories-grid">
      <div v-for="cat in categories" :key="cat.id" class="category-card">
        <div class="category-icon">
          {{ getCategoryIcon(cat.icon) }}
        </div>
        <div class="category-info">
          <h3 class="category-name">{{ cat.name }}</h3>
          <p class="category-meta">排序: {{ cat.sort_order }}</p>
        </div>
        <div class="category-actions">
          <button class="action-btn" @click="openModal(cat)">
            <Edit2 class="w-4 h-4" />
          </button>
          <button class="action-btn delete" @click="handleDelete(cat)">
            <Trash2 class="w-4 h-4" />
          </button>
        </div>
      </div>
      
      <!-- 空状态 -->
      <div v-if="!loading && categories.length === 0" class="empty-state">
        <FolderOpen class="w-12 h-12 text-gray-300" />
        <p>暂无分类数据</p>
      </div>
    </div>
    
    <!-- 编辑弹窗 -->
    <Modal v-model="showModal" :title="isEdit ? '编辑分类' : '添加分类'" size="sm">
      <form @submit.prevent="handleSubmit" class="form">
        <div class="form-group">
          <label class="form-label">分类名称 *</label>
          <input v-model="formData.name" type="text" class="form-control" required placeholder="例: 自然风景" />
        </div>
        <div class="form-group">
          <label class="form-label">图标</label>
          <input v-model="formData.icon" type="text" class="form-control" placeholder="例: 🏔️" />
          <p class="form-hint">支持 Emoji 表情符号</p>
        </div>
        <div class="form-group">
          <label class="form-label">排序</label>
          <input v-model="formData.sort_order" type="number" class="form-control" min="0" />
          <p class="form-hint">数值越小排序越靠前</p>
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
import { Plus, Edit2, Trash2, FolderOpen } from 'lucide-vue-next'
import Modal from '@/components/ui/Modal.vue'
import { categoryApi } from '@/api'
import { useToastStore } from '@/stores/toast'

const toastStore = useToastStore()

const categories = ref([])
const loading = ref(false)
const showModal = ref(false)
const isEdit = ref(false)
const submitting = ref(false)
const editId = ref(null)

const initialFormData = {
  name: '',
  icon: '',
  sort_order: 0
}
const formData = reactive({ ...initialFormData })

const fetchCategories = async () => {
  loading.value = true
  try {
    const res = await categoryApi.getList()
    categories.value = res.data || []
  } catch (error) {
    console.error(error)
  } finally {
    loading.value = false
  }
}

const openModal = (cat = null) => {
  if (cat) {
    isEdit.value = true
    editId.value = cat.id
    Object.assign(formData, {
      name: cat.name,
      icon: cat.icon || '',
      sort_order: cat.sort_order
    })
  } else {
    isEdit.value = false
    editId.value = null
    Object.assign(formData, initialFormData)
  }
  showModal.value = true
}

const handleSubmit = async () => {
  if (!formData.name) {
    toastStore.warning('请输入分类名称')
    return
  }
  
  submitting.value = true
  try {
    if (isEdit.value) {
      await categoryApi.update(editId.value, formData)
      toastStore.success('更新成功')
    } else {
      await categoryApi.create(formData)
      toastStore.success('添加成功')
    }
    showModal.value = false
    fetchCategories()
  } catch (error) {
    toastStore.error(error.message || '操作失败')
  } finally {
    submitting.value = false
  }
}

const getCategoryIcon = (icon) => {
  const iconMap = {
    mountain: '🏔️',
    'mountain-sun': '⛰️',
    landmark: '🏛️',
    'ferris-wheel': '🎡',
    'umbrella-beach': '🏖️',
    home: '🏘️'
  }
  return iconMap[icon] || '📍'
}

const handleDelete = async (cat) => {
  if (!confirm(`确定要删除分类"${cat.name}"吗？删除后该分类下的景点将无法正常显示。`)) return
  
  try {
    await categoryApi.delete(cat.id)
    toastStore.success('删除成功')
    fetchCategories()
  } catch (error) {
    toastStore.error(error.message || '删除失败')
  }
}

onMounted(fetchCategories)
</script>

<style scoped>
.categories-page {
  @apply space-y-4;
}

.toolbar {
  @apply flex items-center justify-between;
}

.toolbar-info {
  @apply text-gray-500;
}

.categories-grid {
  @apply grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4;
}

.category-card {
  @apply bg-white rounded-xl p-5 border border-gray-100;
  @apply flex items-center gap-4;
  @apply hover:shadow-md hover:border-gray-200 transition-all;
}

.category-icon {
  @apply w-12 h-12 rounded-xl bg-primary-50 flex items-center justify-center flex-shrink-0;
  font-size: 1.5rem;
  line-height: 1;
}

.category-info {
  @apply flex-1 min-w-0;
}

.category-name {
  @apply font-semibold text-gray-800 text-base;
}

.category-meta {
  @apply text-sm text-gray-500 mt-0.5;
}

.category-actions {
  @apply flex items-center gap-2;
}

.action-btn {
  @apply p-2 rounded-lg text-gray-400 hover:text-primary-500 hover:bg-primary-50;
  @apply transition-colors;
}

.action-btn.delete {
  @apply hover:text-red-500 hover:bg-red-50;
}

.empty-state {
  @apply col-span-full flex flex-col items-center justify-center py-12 text-gray-400;
}

.form-group {
  @apply space-y-1 mb-4;
}

.form-label {
  @apply block text-sm font-medium text-gray-700;
}

.form-hint {
  font-size: 0.75rem;
  color: #9ca3af;
  margin-top: 0.25rem;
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
