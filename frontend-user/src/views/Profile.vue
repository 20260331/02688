<template>
  <div class="profile-page">
    <div class="page-container">
      <!-- 用户信息卡片 -->
      <div class="profile-card">
        <div class="profile-header">
          <div class="avatar-wrapper">
            <img 
              v-if="userStore.avatar" 
              :src="userStore.avatar" 
              :alt="userStore.username"
              class="avatar"
            />
            <div v-else class="avatar-placeholder">
              <User class="w-12 h-12" />
            </div>
          </div>
          <div class="user-info">
            <h1 class="username">{{ userStore.username }}</h1>
            <p class="email">{{ userStore.userInfo?.email }}</p>
          </div>
          <button @click="showEditModal = true" class="edit-btn">
            <Settings class="w-4 h-4" />
            编辑资料
          </button>
        </div>
        
        <div class="profile-stats">
          <div class="stat-item">
            <span class="stat-value">{{ collections.length }}</span>
            <span class="stat-label">收藏</span>
          </div>
          <div class="stat-item">
            <span class="stat-value">{{ viewCount }}</span>
            <span class="stat-label">浏览</span>
          </div>
        </div>
      </div>
      
      <!-- 标签页 -->
      <div class="tabs">
        <button 
          :class="['tab', { active: activeTab === 'collections' }]"
          @click="activeTab = 'collections'"
        >
          <Heart class="w-4 h-4" />
          我的收藏
        </button>
      </div>
      
      <!-- 收藏列表 -->
      <div class="tab-content">
        <Loading v-if="loading" text="加载中..." />
        
        <Empty 
          v-else-if="collections.length === 0"
          :icon="Heart"
          title="暂无收藏"
          description="去发现有趣的景点并收藏吧"
        >
          <template #action>
            <router-link to="/hot" class="btn btn-primary mt-4">
              去看看热门景点
            </router-link>
          </template>
        </Empty>
        
        <div v-else class="collections-grid">
          <div 
            v-for="item in collections" 
            :key="item.id"
            class="collection-item"
          >
            <AttractionCard :attraction="item.attraction" />
            <button 
              @click="handleRemoveCollection(item.attraction.id)"
              class="remove-btn"
            >
              <X class="w-4 h-4" />
            </button>
          </div>
        </div>
      </div>
    </div>
    
    <!-- 编辑资料弹窗 -->
    <Modal v-model="showEditModal" title="编辑资料">
      <form @submit.prevent="handleUpdateProfile" class="edit-form">
        <div class="form-group">
          <label>头像链接</label>
          <input 
            v-model="editForm.avatar"
            type="text"
            class="w-full px-4 py-3 rounded-lg border border-gray-200 focus:outline-none focus:border-primary-500 focus:ring-2 focus:ring-primary-500/20 transition-all"
            placeholder="输入头像图片链接"
          />
        </div>
        <div class="form-group">
          <label>邮箱</label>
          <input 
            v-model="editForm.email"
            type="email"
            class="w-full px-4 py-3 rounded-lg border border-gray-200 focus:outline-none focus:border-primary-500 focus:ring-2 focus:ring-primary-500/20 transition-all"
            placeholder="输入邮箱"
          />
        </div>
        <div class="form-group">
          <label>手机号</label>
          <input 
            v-model="editForm.phone"
            type="tel"
            class="w-full px-4 py-3 rounded-lg border border-gray-200 focus:outline-none focus:border-primary-500 focus:ring-2 focus:ring-primary-500/20 transition-all"
            placeholder="输入手机号"
          />
        </div>
        <div class="form-actions">
          <button type="button" @click="showEditModal = false" class="btn btn-secondary">
            取消
          </button>
          <button type="submit" :disabled="saving" class="btn btn-primary">
            {{ saving ? '保存中...' : '保存' }}
          </button>
        </div>
      </form>
    </Modal>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { useUserStore } from '@/stores/user'
import { useToastStore } from '@/stores/toast'
import { collectionApi } from '@/api'
import AttractionCard from '@/components/ui/AttractionCard.vue'
import Loading from '@/components/ui/Loading.vue'
import Empty from '@/components/ui/Empty.vue'
import Modal from '@/components/ui/Modal.vue'
import { User, Settings, Heart, X } from 'lucide-vue-next'

const userStore = useUserStore()
const toastStore = useToastStore()

const loading = ref(true)
const saving = ref(false)
const showEditModal = ref(false)
const activeTab = ref('collections')
const collections = ref([])
const viewCount = ref(0)

const editForm = reactive({
  avatar: '',
  email: '',
  phone: ''
})

const fetchCollections = async () => {
  loading.value = true
  try {
    const res = await collectionApi.getList({ page_size: 100 })
    collections.value = res.data.list || []
  } catch (error) {
    console.error('获取收藏失败:', error)
  } finally {
    loading.value = false
  }
}

const handleRemoveCollection = async (attractionId) => {
  try {
    await collectionApi.remove(attractionId)
    collections.value = collections.value.filter(
      item => item.attraction.id !== attractionId
    )
    toastStore.success('已取消收藏')
  } catch (error) {
    console.error('取消收藏失败:', error)
  }
}

const handleUpdateProfile = async () => {
  saving.value = true
  try {
    await userStore.updateProfile(editForm)
    showEditModal.value = false
    toastStore.success('资料更新成功')
  } catch (error) {
    console.error('更新资料失败:', error)
  } finally {
    saving.value = false
  }
}

onMounted(() => {
  // 初始化编辑表单
  editForm.avatar = userStore.userInfo?.avatar || ''
  editForm.email = userStore.userInfo?.email || ''
  editForm.phone = userStore.userInfo?.phone || ''
  
  fetchCollections()
})
</script>

<style scoped>
.profile-page {
  @apply min-h-screen py-8;
}

.page-container {
  @apply max-w-4xl mx-auto px-4;
}

/* 用户卡片 */
.profile-card {
  @apply bg-white rounded-2xl shadow-card overflow-hidden mb-8;
}

.profile-header {
  @apply relative p-6 flex flex-col md:flex-row items-center gap-6;
  @apply bg-gradient-to-r from-primary-500 to-secondary-500;
}

.avatar-wrapper {
  @apply relative;
}

.avatar {
  @apply w-24 h-24 rounded-full object-cover border-4 border-white;
}

.avatar-placeholder {
  @apply w-24 h-24 rounded-full bg-white/20 flex items-center justify-center text-white;
}

.user-info {
  @apply text-center md:text-left text-white flex-1;
}

.username {
  @apply text-2xl font-bold;
}

.email {
  @apply text-white/80;
}

.edit-btn {
  @apply flex items-center gap-2 px-4 py-2 rounded-lg;
  @apply bg-white/20 text-white hover:bg-white/30;
  @apply transition-colors;
}

.profile-stats {
  @apply flex justify-center gap-12 py-6 bg-white;
}

.stat-item {
  @apply text-center;
}

.stat-value {
  @apply block text-2xl font-bold text-gray-800;
}

.stat-label {
  @apply text-gray-500;
}

/* 标签页 */
.tabs {
  @apply flex gap-2 mb-6;
}

.tab {
  @apply flex items-center gap-2 px-4 py-2 rounded-lg font-medium;
  @apply text-gray-600 hover:bg-gray-100;
  @apply transition-colors;
}

.tab.active {
  @apply bg-primary-500 text-white hover:bg-primary-600;
}

/* 收藏列表 */
.collections-grid {
  @apply grid grid-cols-1 md:grid-cols-2 gap-6;
}

.collection-item {
  @apply relative;
}

.remove-btn {
  @apply absolute top-2 right-2 z-10;
  @apply w-8 h-8 rounded-full bg-white shadow-md;
  @apply flex items-center justify-center text-gray-400;
  @apply hover:text-red-500 hover:bg-red-50;
  @apply transition-colors;
}

/* 编辑表单 */
.edit-form {
  @apply space-y-4;
}

.form-group {
  @apply space-y-1;
}

.form-group label {
  @apply block text-sm font-medium text-gray-700;
}

.form-actions {
  @apply flex justify-end gap-3 pt-4;
}
</style>
