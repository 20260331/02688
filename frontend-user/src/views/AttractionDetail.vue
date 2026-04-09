<template>
  <div class="detail-page">
    <Loading v-if="loading" fullscreen text="加载中..." />
    
    <template v-else-if="attraction">
      <!-- 头部图片 -->
      <div class="hero-section">
        <img 
          :src="attraction.cover_image" 
          :alt="attraction.name"
          class="hero-image"
        />
        <div class="hero-overlay"></div>
        <div class="hero-content">
          <button @click="router.back()" class="back-btn">
            <ArrowLeft class="w-5 h-5" />
          </button>
          <div class="hero-info">
            <span v-if="attraction.category" class="category-badge">
              {{ attraction.category.name }}
            </span>
            <h1 class="attraction-name">{{ attraction.name }}</h1>
            <div class="location">
              <MapPin class="w-5 h-5" />
              <span>{{ attraction.province }} · {{ attraction.city }}</span>
            </div>
          </div>
        </div>
      </div>
      
      <!-- 主要内容 -->
      <div class="content-container">
        <div class="main-content">
          <!-- 信息卡片 -->
          <div class="info-cards">
            <div class="info-card">
              <Star class="card-icon text-accent-500" />
              <span class="card-value">{{ attraction.rating }}</span>
              <span class="card-label">评分</span>
            </div>
            <div class="info-card">
              <Ticket class="card-icon text-primary-500" />
              <span class="card-value">
                {{ attraction.price === 0 ? '免费' : `¥${attraction.price}` }}
              </span>
              <span class="card-label">门票</span>
            </div>
            <div class="info-card">
              <Eye class="card-icon text-secondary-500" />
              <span class="card-value">{{ formatViews(attraction.view_count) }}</span>
              <span class="card-label">浏览</span>
            </div>
            <div class="info-card">
              <Clock class="card-icon text-purple-500" />
              <span class="card-value text-sm">{{ attraction.open_time || '全天' }}</span>
              <span class="card-label">开放时间</span>
            </div>
          </div>
          
          <!-- 标签 -->
          <div v-if="attraction.tags?.length" class="tags-section">
            <span v-for="tag in attraction.tags" :key="tag" class="tag">
              {{ tag }}
            </span>
          </div>
          
          <!-- 描述 -->
          <div class="description-section">
            <h2 class="section-title">景点介绍</h2>
            <p class="description">{{ attraction.description }}</p>
          </div>
          
          <!-- 地址 -->
          <div class="address-section">
            <h2 class="section-title">详细地址</h2>
            <div class="address-card">
              <MapPin class="w-5 h-5 text-primary-500" />
              <span>{{ attraction.address || `${attraction.province}${attraction.city}` }}</span>
            </div>
          </div>
          
          <!-- 图片集 -->
          <div v-if="attraction.images?.length > 1" class="gallery-section">
            <h2 class="section-title">景点图片</h2>
            <div class="gallery-grid">
              <img 
                v-for="(img, index) in attraction.images" 
                :key="index"
                :src="img"
                :alt="`${attraction.name} - ${index + 1}`"
                class="gallery-image"
                @click="currentImageIndex = index"
              />
            </div>
          </div>
        </div>
        
        <!-- 侧边栏 -->
        <div class="sidebar">
          <div class="action-card">
            <button 
              @click="handleCollect"
              :class="['collect-btn', { collected: attraction.is_collected }]"
              :disabled="collectLoading"
            >
              <Heart :class="['w-5 h-5', { 'fill-current': attraction.is_collected }]" />
              <span>{{ attraction.is_collected ? '已收藏' : '收藏' }}</span>
            </button>
            <button class="share-btn" @click="handleShare">
              <Share2 class="w-5 h-5" />
              <span>分享</span>
            </button>
          </div>
        </div>
      </div>
    </template>
    
    <!-- 404 -->
    <Empty 
      v-else
      title="景点不存在"
      description="该景点可能已被删除或下架"
    >
      <template #action>
        <router-link to="/" class="btn btn-primary mt-4">返回首页</router-link>
      </template>
    </Empty>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useUserStore } from '@/stores/user'
import { useToastStore } from '@/stores/toast'
import { attractionApi, collectionApi } from '@/api'
import Loading from '@/components/ui/Loading.vue'
import Empty from '@/components/ui/Empty.vue'
import { 
  ArrowLeft, MapPin, Star, Ticket, Eye, Clock, Heart, Share2 
} from 'lucide-vue-next'

const route = useRoute()
const router = useRouter()
const userStore = useUserStore()
const toastStore = useToastStore()

const loading = ref(true)
const collectLoading = ref(false)
const attraction = ref(null)
const currentImageIndex = ref(0)

const formatViews = (count) => {
  if (count >= 10000) {
    return (count / 10000).toFixed(1) + '万'
  }
  return count
}

const fetchDetail = async () => {
  loading.value = true
  try {
    const res = await attractionApi.getDetail(route.params.id)
    attraction.value = res.data
  } catch (error) {
    console.error('获取详情失败:', error)
    attraction.value = null
  } finally {
    loading.value = false
  }
}

const handleCollect = async () => {
  if (!userStore.isLoggedIn) {
    toastStore.warning('请先登录')
    router.push('/login')
    return
  }
  
  collectLoading.value = true
  try {
    if (attraction.value.is_collected) {
      await collectionApi.remove(attraction.value.id)
      attraction.value.is_collected = false
      toastStore.success('已取消收藏')
    } else {
      await collectionApi.add(attraction.value.id)
      attraction.value.is_collected = true
      toastStore.success('收藏成功')
    }
  } catch (error) {
    console.error('收藏操作失败:', error)
  } finally {
    collectLoading.value = false
  }
}

const handleShare = () => {
  if (navigator.share) {
    navigator.share({
      title: attraction.value.name,
      text: attraction.value.description,
      url: window.location.href
    })
  } else {
    navigator.clipboard.writeText(window.location.href)
    toastStore.success('链接已复制')
  }
}

onMounted(() => {
  fetchDetail()
})
</script>

<style scoped>
.detail-page {
  @apply min-h-screen;
}

/* Hero 区域 */
.hero-section {
  @apply relative h-[400px] md:h-[500px];
}

.hero-image {
  @apply absolute inset-0 w-full h-full object-cover;
}

.hero-overlay {
  @apply absolute inset-0;
  background: linear-gradient(to bottom, rgba(0,0,0,0.2) 0%, rgba(0,0,0,0.6) 100%);
}

.hero-content {
  @apply absolute inset-0 flex flex-col justify-between p-6;
}

.back-btn {
  @apply w-10 h-10 rounded-full bg-white/20 backdrop-blur-sm text-white;
  @apply flex items-center justify-center;
  @apply hover:bg-white/30 transition-colors;
}

.hero-info {
  @apply text-white;
}

.category-badge {
  @apply inline-block px-3 py-1 rounded-full text-sm font-medium;
  @apply bg-white/20 backdrop-blur-sm mb-3;
}

.attraction-name {
  @apply text-3xl md:text-4xl font-bold mb-3;
}

.location {
  @apply flex items-center gap-2 text-white/90;
}

/* 内容区域 */
.content-container {
  @apply max-w-7xl mx-auto px-4 py-8;
  @apply flex flex-col lg:flex-row gap-8;
}

.main-content {
  @apply flex-1 space-y-8;
}

.sidebar {
  @apply w-full lg:w-80 flex-shrink-0;
}

/* 信息卡片 */
.info-cards {
  @apply grid grid-cols-2 md:grid-cols-4 gap-4 -mt-20 relative z-10;
}

.info-card {
  @apply bg-white rounded-xl p-4 shadow-card text-center;
}

.card-icon {
  @apply w-8 h-8 mx-auto mb-2;
}

.card-value {
  @apply block text-xl font-bold text-gray-800;
}

.card-label {
  @apply text-sm text-gray-500;
}

/* 标签 */
.tags-section {
  @apply flex flex-wrap gap-2;
}

.tag {
  @apply px-3 py-1.5 rounded-full text-sm font-medium;
  @apply bg-primary-50 text-primary-600;
}

/* 描述 */
.section-title {
  @apply text-lg font-semibold text-gray-800 mb-3;
}

.description {
  @apply text-gray-600 leading-relaxed;
}

/* 地址 */
.address-card {
  @apply flex items-center gap-3 p-4 bg-gray-50 rounded-lg;
}

/* 图片集 */
.gallery-grid {
  @apply grid grid-cols-2 md:grid-cols-3 gap-4;
}

.gallery-image {
  @apply rounded-lg aspect-[4/3] object-cover cursor-pointer;
  @apply hover:opacity-90 transition-opacity;
}

/* 侧边栏 */
.action-card {
  @apply bg-white rounded-xl p-4 shadow-card space-y-3;
  @apply sticky top-24;
}

.collect-btn,
.share-btn {
  @apply w-full flex items-center justify-center gap-2 py-3 rounded-lg font-medium;
  @apply transition-all duration-200;
}

.collect-btn {
  @apply bg-primary-500 text-white hover:bg-primary-600;
}

.collect-btn.collected {
  @apply bg-red-500 hover:bg-red-600;
}

.share-btn {
  @apply bg-gray-100 text-gray-700 hover:bg-gray-200;
}
</style>
