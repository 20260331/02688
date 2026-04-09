<template>
  <div class="hot-page">
    <div class="page-container">
      <!-- 页面标题 -->
      <div class="page-header">
        <h1 class="page-title">热门景点</h1>
        <p class="page-desc">发现最受欢迎的旅游目的地</p>
      </div>
      
      <!-- 筛选栏 -->
      <div class="filter-bar">
        <div class="filter-tabs">
          <button 
            :class="['filter-tab', { active: !currentCategory }]"
            @click="currentCategory = null"
          >
            全部
          </button>
          <button 
            v-for="cat in categories" 
            :key="cat.id"
            :class="['filter-tab', { active: currentCategory === cat.id }]"
            @click="currentCategory = cat.id"
          >
            {{ cat.name }}
          </button>
        </div>
        
        <div class="sort-select">
          <select v-model="sortBy" class="px-4 py-2 rounded-lg border border-gray-200 bg-white focus:outline-none focus:border-primary-500 transition-all">
            <option value="view_count">按热度</option>
            <option value="rating">按评分</option>
            <option value="price">按价格</option>
          </select>
        </div>
      </div>
      
      <!-- 加载状态 -->
      <Loading v-if="loading" text="加载中..." />
      
      <!-- 空状态 -->
      <Empty 
        v-else-if="attractions.length === 0"
        title="暂无景点"
        description="换个筛选条件试试吧"
      />
      
      <!-- 景点列表 -->
      <div v-else class="attractions-grid">
        <AttractionCard 
          v-for="(attraction, index) in attractions" 
          :key="attraction.id"
          :attraction="attraction"
          class="animate-slide-up"
          :style="{ animationDelay: `${index * 0.03}s` }"
        />
      </div>
      
      <!-- 分页 -->
      <div v-if="totalPages > 1" class="pagination">
        <button 
          :disabled="page === 1"
          @click="page--"
          class="page-btn"
        >
          <ChevronLeft class="w-5 h-5" />
        </button>
        
        <span class="page-info">{{ page }} / {{ totalPages }}</span>
        
        <button 
          :disabled="page >= totalPages"
          @click="page++"
          class="page-btn"
        >
          <ChevronRight class="w-5 h-5" />
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, watch, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import { attractionApi, categoryApi } from '@/api'
import AttractionCard from '@/components/ui/AttractionCard.vue'
import Loading from '@/components/ui/Loading.vue'
import Empty from '@/components/ui/Empty.vue'
import { ChevronLeft, ChevronRight } from 'lucide-vue-next'

const route = useRoute()

const loading = ref(true)
const categories = ref([])
const attractions = ref([])
const currentCategory = ref(null)
const sortBy = ref('view_count')
const page = ref(1)
const pageSize = ref(12)
const total = ref(0)
const totalPages = ref(0)

const fetchCategories = async () => {
  try {
    const res = await categoryApi.getList()
    categories.value = res.data || []
  } catch (error) {
    console.error('获取分类失败:', error)
  }
}

const fetchAttractions = async () => {
  loading.value = true
  try {
    const params = {
      page: page.value,
      page_size: pageSize.value,
      sort_by: sortBy.value,
      sort_order: 'desc'
    }
    
    if (currentCategory.value) {
      params.category_id = currentCategory.value
    }
    
    if (route.query.keyword) {
      params.keyword = route.query.keyword
    }
    
    const res = await attractionApi.getList(params)
    attractions.value = res.data.list || []
    total.value = res.data.total || 0
    totalPages.value = res.data.total_pages || 0
  } catch (error) {
    console.error('获取景点失败:', error)
  } finally {
    loading.value = false
  }
}

watch([currentCategory, sortBy, page], () => {
  fetchAttractions()
})

watch(() => route.query.category, (val) => {
  if (val) {
    currentCategory.value = parseInt(val)
  }
})

onMounted(() => {
  if (route.query.category) {
    currentCategory.value = parseInt(route.query.category)
  }
  fetchCategories()
  fetchAttractions()
})
</script>

<style scoped>
.hot-page {
  @apply min-h-screen py-8;
}

.page-container {
  @apply max-w-7xl mx-auto px-4;
}

.page-header {
  @apply text-center mb-8;
}

.page-title {
  @apply text-3xl font-bold text-gray-800 mb-2;
}

.page-desc {
  @apply text-gray-500;
}

.filter-bar {
  @apply flex flex-col md:flex-row md:items-center justify-between gap-4 mb-8;
  @apply bg-white rounded-xl p-4 shadow-card;
}

.filter-tabs {
  @apply flex flex-wrap gap-2;
}

.filter-tab {
  @apply px-4 py-2 rounded-lg text-sm font-medium;
  @apply text-gray-600 hover:bg-gray-100;
  @apply transition-all duration-200;
}

.filter-tab.active {
  @apply bg-primary-500 text-white hover:bg-primary-600;
}

.sort-select select {
  @apply w-32 py-2;
}

.attractions-grid {
  @apply grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6;
}

.pagination {
  @apply flex items-center justify-center gap-4 mt-12;
}

.page-btn {
  @apply p-2 rounded-lg bg-white shadow-card;
  @apply hover:bg-gray-50 disabled:opacity-50 disabled:cursor-not-allowed;
  @apply transition-colors;
}

.page-info {
  @apply text-gray-600 font-medium;
}
</style>
