<template>
  <div class="home-page">
    <!-- Hero Banner -->
    <section class="hero">
      <div class="hero-bg"></div>
      <div class="hero-content">
        <h1 class="hero-title animate-slide-up">发现世界之美</h1>
        <p class="hero-subtitle animate-slide-up" style="animation-delay: 0.1s">
          探索最美风景，开启精彩旅程
        </p>
        
        <!-- 搜索框 -->
        <div class="search-box animate-slide-up" style="animation-delay: 0.2s">
          <Search class="search-icon" />
          <input 
            v-model="searchKeyword"
            type="text"
            placeholder="搜索景点、城市..."
            @keyup.enter="handleSearch"
          />
          <button @click="handleSearch" class="search-btn">搜索</button>
        </div>
      </div>
    </section>
    
    <!-- 分类入口 -->
    <section class="categories-section">
      <div class="section-container">
        <h2 class="section-title">探索分类</h2>
        <div class="categories-grid">
          <router-link 
            v-for="(category, index) in categories" 
            :key="category.id"
            :to="`/hot?category=${category.id}`"
            class="category-card animate-slide-up"
            :style="{ animationDelay: `${index * 0.05}s` }"
          >
            <div class="category-icon" :style="{ background: getCategoryColor(index) }">
              <component :is="getCategoryIcon(category.icon)" />
            </div>
            <span class="category-name">{{ category.name }}</span>
            <span class="category-count">{{ category.attraction_count }} 个景点</span>
          </router-link>
        </div>
      </div>
    </section>
    
    <!-- 热门推荐 -->
    <section class="hot-section">
      <div class="section-container">
        <div class="section-header">
          <h2 class="section-title">热门景点</h2>
          <router-link to="/hot" class="view-all">
            查看全部 <ChevronRight class="w-4 h-4" />
          </router-link>
        </div>
        
        <Loading v-if="loading" text="加载中..." />
        
        <div v-else class="attractions-grid">
          <AttractionCard 
            v-for="(attraction, index) in hotAttractions" 
            :key="attraction.id"
            :attraction="attraction"
            class="animate-slide-up"
            :style="{ animationDelay: `${index * 0.05}s` }"
          />
        </div>
      </div>
    </section>
    
    <!-- 个性化推荐 -->
    <section v-if="recommendAttractions.length > 0" class="recommend-section">
      <div class="section-container">
        <div class="section-header">
          <h2 class="section-title">为你推荐</h2>
          <router-link to="/recommend" class="view-all">
            查看全部 <ChevronRight class="w-4 h-4" />
          </router-link>
        </div>
        
        <div class="attractions-grid">
          <AttractionCard 
            v-for="(attraction, index) in recommendAttractions" 
            :key="attraction.id"
            :attraction="attraction"
            class="animate-slide-up"
            :style="{ animationDelay: `${index * 0.05}s` }"
          />
        </div>
      </div>
    </section>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { attractionApi, categoryApi } from '@/api'
import AttractionCard from '@/components/ui/AttractionCard.vue'
import Loading from '@/components/ui/Loading.vue'
import { Search, ChevronRight, Mountain, Landmark, Palmtree, Waves, Sun, Home } from 'lucide-vue-next'

const router = useRouter()

const loading = ref(true)
const searchKeyword = ref('')
const categories = ref([])
const hotAttractions = ref([])
const recommendAttractions = ref([])

const categoryIcons = {
  'mountain': Mountain,
  'landmark': Landmark,
  'ferris-wheel': Palmtree,
  'umbrella-beach': Waves,
  'mountain-sun': Sun,
  'home': Home
}

const categoryColors = [
  'linear-gradient(135deg, #10B981 0%, #34D399 100%)',
  'linear-gradient(135deg, #3B82F6 0%, #60A5FA 100%)',
  'linear-gradient(135deg, #F59E0B 0%, #FBBF24 100%)',
  'linear-gradient(135deg, #06B6D4 0%, #22D3EE 100%)',
  'linear-gradient(135deg, #8B5CF6 0%, #A78BFA 100%)',
  'linear-gradient(135deg, #EC4899 0%, #F472B6 100%)'
]

const getCategoryIcon = (icon) => categoryIcons[icon] || Mountain
const getCategoryColor = (index) => categoryColors[index % categoryColors.length]

const handleSearch = () => {
  if (searchKeyword.value.trim()) {
    router.push(`/hot?keyword=${encodeURIComponent(searchKeyword.value)}`)
  }
}

const fetchData = async () => {
  loading.value = true
  try {
    const [catRes, hotRes, recRes] = await Promise.all([
      categoryApi.getList(),
      attractionApi.getHot(8),
      attractionApi.getRecommend(4)
    ])
    
    categories.value = catRes.data || []
    hotAttractions.value = hotRes.data || []
    recommendAttractions.value = recRes.data || []
  } catch (error) {
    console.error('获取数据失败:', error)
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  fetchData()
})
</script>

<style scoped>
.home-page {
  @apply pb-12;
}

/* Hero 区域 */
.hero {
  @apply relative h-[500px] flex items-center justify-center;
  @apply overflow-hidden;
}

.hero-bg {
  @apply absolute inset-0;
  background: linear-gradient(135deg, #10B981 0%, #3B82F6 50%, #8B5CF6 100%);
}

.hero-bg::before {
  content: '';
  @apply absolute inset-0;
  background: url("data:image/svg+xml,%3Csvg width='60' height='60' viewBox='0 0 60 60' xmlns='http://www.w3.org/2000/svg'%3E%3Cg fill='none' fill-rule='evenodd'%3E%3Cg fill='%23ffffff' fill-opacity='0.05'%3E%3Cpath d='M36 34v-4h-2v4h-4v2h4v4h2v-4h4v-2h-4zm0-30V0h-2v4h-4v2h4v4h2V6h4V4h-4zM6 34v-4H4v4H0v2h4v4h2v-4h4v-2H6zM6 4V0H4v4H0v2h4v4h2V6h4V4H6z'/%3E%3C/g%3E%3C/g%3E%3C/svg%3E");
}

.hero-content {
  @apply relative z-10 text-center text-white px-4;
}

.hero-title {
  @apply text-5xl md:text-6xl font-bold mb-4;
  @apply font-display;
  text-shadow: 0 4px 20px rgba(0, 0, 0, 0.2);
}

.hero-subtitle {
  @apply text-xl md:text-2xl mb-8 opacity-90;
}

.search-box {
  @apply flex items-center bg-white rounded-full p-2 pl-5;
  @apply max-w-xl mx-auto shadow-xl;
}

.search-icon {
  @apply w-5 h-5 text-gray-400;
}

.search-box input {
  @apply flex-1 px-4 py-2 text-gray-800 bg-transparent;
  @apply outline-none text-lg;
}

.search-btn {
  @apply px-8 py-3 bg-primary-500 text-white rounded-full font-medium;
  @apply hover:bg-primary-600 transition-colors;
}

/* 通用区域样式 */
.section-container {
  @apply max-w-7xl mx-auto px-4;
}

.section-header {
  @apply flex items-center justify-between mb-6;
}

.section-title {
  @apply text-2xl font-bold text-gray-800;
}

.view-all {
  @apply flex items-center gap-1 text-primary-600 font-medium;
  @apply hover:text-primary-700 transition-colors;
}

/* 分类区域 */
.categories-section {
  @apply py-16 -mt-16 relative z-20;
}

.categories-grid {
  @apply grid grid-cols-2 md:grid-cols-3 lg:grid-cols-6 gap-4;
}

.category-card {
  @apply flex flex-col items-center p-6 bg-white rounded-xl;
  @apply shadow-card hover:shadow-card-hover;
  @apply transition-all duration-300 hover:-translate-y-1;
}

.category-icon {
  @apply w-14 h-14 rounded-xl flex items-center justify-center text-white mb-3;
}

.category-icon svg {
  @apply w-7 h-7;
}

.category-name {
  @apply font-medium text-gray-800;
}

.category-count {
  @apply text-sm text-gray-400 mt-1;
}

/* 景点列表 */
.hot-section,
.recommend-section {
  @apply py-12;
}

.recommend-section {
  @apply bg-gray-50/50;
}

.attractions-grid {
  @apply grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6;
}
</style>
