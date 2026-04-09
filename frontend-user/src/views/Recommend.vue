<template>
  <div class="recommend-page">
    <div class="page-container">
      <!-- 页面标题 -->
      <div class="page-header">
        <div class="header-icon">
          <Sparkles class="w-8 h-8" />
        </div>
        <h1 class="page-title">为你推荐</h1>
        <p class="page-desc">基于你的浏览偏好，精心挑选的旅游目的地</p>
      </div>
      
      <!-- 加载状态 -->
      <Loading v-if="loading" text="正在分析你的偏好..." />
      
      <!-- 未登录提示 -->
      <div v-else-if="!userStore.isLoggedIn" class="login-prompt">
        <div class="prompt-card">
          <User class="prompt-icon" />
          <h3>登录获取个性化推荐</h3>
          <p>登录后，我们将根据你的浏览记录和收藏，为你推荐最适合的旅游目的地</p>
          <router-link to="/login" class="btn btn-primary">立即登录</router-link>
        </div>
      </div>
      
      <!-- 空状态 -->
      <Empty 
        v-else-if="attractions.length === 0"
        :icon="Compass"
        title="暂无推荐"
        description="多浏览一些景点，我们就能更好地了解你的喜好"
      >
        <template #action>
          <router-link to="/hot" class="btn btn-primary mt-4">
            去看看热门景点
          </router-link>
        </template>
      </Empty>
      
      <!-- 推荐列表 -->
      <div v-else class="attractions-grid">
        <AttractionCard 
          v-for="(attraction, index) in attractions" 
          :key="attraction.id"
          :attraction="attraction"
          class="animate-slide-up"
          :style="{ animationDelay: `${index * 0.05}s` }"
        />
      </div>
      
      <!-- 加载更多 -->
      <div v-if="attractions.length > 0 && hasMore" class="load-more">
        <button @click="loadMore" :disabled="loadingMore" class="btn btn-outline">
          <Loader2 v-if="loadingMore" class="w-4 h-4 animate-spin mr-2" />
          {{ loadingMore ? '加载中...' : '加载更多' }}
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useUserStore } from '@/stores/user'
import { attractionApi } from '@/api'
import AttractionCard from '@/components/ui/AttractionCard.vue'
import Loading from '@/components/ui/Loading.vue'
import Empty from '@/components/ui/Empty.vue'
import { Sparkles, User, Compass, Loader2 } from 'lucide-vue-next'

const userStore = useUserStore()

const loading = ref(true)
const loadingMore = ref(false)
const attractions = ref([])
const page = ref(1)
const hasMore = ref(true)

const fetchRecommendations = async (isLoadMore = false) => {
  if (isLoadMore) {
    loadingMore.value = true
  } else {
    loading.value = true
  }
  
  try {
    const res = await attractionApi.getRecommend(12)
    
    if (isLoadMore) {
      attractions.value.push(...(res.data || []))
    } else {
      attractions.value = res.data || []
    }
    
    // 简单判断是否还有更多
    hasMore.value = (res.data || []).length >= 12
  } catch (error) {
    console.error('获取推荐失败:', error)
  } finally {
    loading.value = false
    loadingMore.value = false
  }
}

const loadMore = () => {
  page.value++
  fetchRecommendations(true)
}

onMounted(() => {
  if (userStore.isLoggedIn) {
    fetchRecommendations()
  } else {
    loading.value = false
  }
})
</script>

<style scoped>
.recommend-page {
  @apply min-h-screen py-8;
}

.page-container {
  @apply max-w-7xl mx-auto px-4;
}

.page-header {
  @apply text-center mb-12;
}

.header-icon {
  @apply w-16 h-16 mx-auto mb-4 rounded-2xl;
  @apply bg-gradient-to-br from-primary-500 to-secondary-500;
  @apply flex items-center justify-center text-white;
}

.page-title {
  @apply text-3xl font-bold text-gray-800 mb-2;
}

.page-desc {
  @apply text-gray-500;
}

.login-prompt {
  @apply flex items-center justify-center py-12;
}

.prompt-card {
  @apply max-w-md text-center p-8 bg-white rounded-2xl shadow-card;
}

.prompt-icon {
  @apply w-16 h-16 mx-auto mb-4 p-4 rounded-full;
  @apply bg-primary-100 text-primary-600;
}

.prompt-card h3 {
  @apply text-xl font-semibold text-gray-800 mb-2;
}

.prompt-card p {
  @apply text-gray-500 mb-6;
}

.attractions-grid {
  @apply grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6;
}

.load-more {
  @apply flex justify-center mt-12;
}
</style>
