<template>
  <div class="dashboard">
    <!-- 欢迎区域 -->
    <div class="welcome-section">
      <div class="welcome-content">
        <h2 class="welcome-title">欢迎回来，{{ userName }} 👋</h2>
        <p class="welcome-subtitle">这是您的数据概览面板</p>
      </div>
      <div class="welcome-date">
        <Calendar class="w-5 h-5" />
        <span>{{ currentDate }}</span>
      </div>
    </div>
    
    <!-- 统计卡片 -->
    <div class="stats-grid">
      <StatCard 
        :icon="Users" 
        label="总用户数" 
        :value="stats.totalUsers"
        iconBg="#EFF6FF"
        iconColor="#3B82F6"
      />
      <StatCard 
        :icon="Mountain" 
        label="景点数量" 
        :value="stats.totalAttractions"
        iconBg="#F0FDF4"
        iconColor="#22C55E"
      />
      <StatCard 
        :icon="Eye" 
        label="总浏览量" 
        :value="stats.totalViews"
        iconBg="#FEF3C7"
        iconColor="#F59E0B"
      />
      <StatCard 
        :icon="Heart" 
        label="收藏总数" 
        :value="stats.totalCollections"
        iconBg="#FEE2E2"
        iconColor="#EF4444"
      />
    </div>
    
    <!-- 图表区域 -->
    <div class="charts-section">
      <div class="chart-card">
        <div class="chart-header">
          <h3 class="chart-title">景点热度排行</h3>
        </div>
        <div class="chart-body">
          <Bar v-if="chartData.labels.length" :data="chartData" :options="chartOptions" />
          <div v-else class="chart-empty">
            <BarChart3 class="w-12 h-12 text-gray-300" />
            <p>暂无数据</p>
          </div>
        </div>
      </div>
      
      <div class="chart-card">
        <div class="chart-header">
          <h3 class="chart-title">分类分布</h3>
        </div>
        <div class="chart-body">
          <Doughnut v-if="categoryChartData.labels.length" :data="categoryChartData" :options="doughnutOptions" />
          <div v-else class="chart-empty">
            <PieChart class="w-12 h-12 text-gray-300" />
            <p>暂无数据</p>
          </div>
        </div>
      </div>
    </div>
    
    <!-- 快速操作 -->
    <div class="quick-actions">
      <h3 class="section-title">快速操作</h3>
      <div class="actions-grid">
        <router-link to="/attractions" class="action-card">
          <Mountain class="w-6 h-6 text-primary-500" />
          <span>管理景点</span>
        </router-link>
        <router-link to="/categories" class="action-card">
          <FolderOpen class="w-6 h-6 text-green-500" />
          <span>管理分类</span>
        </router-link>
        <router-link to="/users" class="action-card">
          <Users class="w-6 h-6 text-amber-500" />
          <span>管理用户</span>
        </router-link>
        <router-link to="/crawler" class="action-card">
          <Download class="w-6 h-6 text-purple-500" />
          <span>数据爬取</span>
        </router-link>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { Bar, Doughnut } from 'vue-chartjs'
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  BarElement,
  Title,
  Tooltip,
  Legend,
  ArcElement
} from 'chart.js'
import { 
  Calendar, Users, Mountain, Eye, Heart, 
  BarChart3, PieChart, FolderOpen, Download 
} from 'lucide-vue-next'
import StatCard from '@/components/ui/StatCard.vue'
import { useUserStore } from '@/stores/user'
import { adminApi, categoryApi } from '@/api'

ChartJS.register(CategoryScale, LinearScale, BarElement, Title, Tooltip, Legend, ArcElement)

const userStore = useUserStore()
const userName = computed(() => userStore.userInfo?.username || '管理员')

const currentDate = computed(() => {
  const now = new Date()
  return now.toLocaleDateString('zh-CN', { 
    year: 'numeric', 
    month: 'long', 
    day: 'numeric',
    weekday: 'long'
  })
})

const stats = ref({
  totalUsers: 0,
  totalAttractions: 0,
  totalViews: 0,
  totalCollections: 0
})

const chartData = ref({
  labels: [],
  datasets: [{
    label: '浏览量',
    data: [],
    backgroundColor: 'rgba(59, 130, 246, 0.8)',
    borderRadius: 8
  }]
})

const categoryChartData = ref({
  labels: [],
  datasets: [{
    data: [],
    backgroundColor: [
      '#3B82F6', '#22C55E', '#F59E0B', '#EF4444', 
      '#8B5CF6', '#06B6D4', '#EC4899', '#F97316'
    ]
  }]
})

const chartOptions = {
  responsive: true,
  maintainAspectRatio: false,
  plugins: {
    legend: { display: false }
  },
  scales: {
    y: {
      beginAtZero: true,
      grid: { color: 'rgba(0,0,0,0.05)' }
    },
    x: {
      grid: { display: false }
    }
  }
}

const doughnutOptions = {
  responsive: true,
  maintainAspectRatio: false,
  plugins: {
    legend: {
      position: 'right'
    }
  }
}

const fetchData = async () => {
  try {
    // 获取统计概览（后端返回 snake_case，转为 camelCase）
    const overviewRes = await adminApi.getStatisticsOverview()
    const d = overviewRes.data
    stats.value = {
      totalUsers: d.total_users ?? 0,
      totalAttractions: d.total_attractions ?? 0,
      totalViews: d.total_views ?? 0,
      totalCollections: d.total_collections ?? 0
    }
    
    // 获取景点统计（后端返回 hot_attractions）
    const attractionRes = await adminApi.getAttractionStatistics()
    const hotList = attractionRes.data?.hot_attractions || []
    if (hotList.length) {
      chartData.value.labels = hotList.map(a => a.name)
      chartData.value.datasets[0].data = hotList.map(a => a.view_count ?? 0)
    }
    
    // 获取分类数据（使用 category_distribution 若已有，否则用列表）
    const dist = overviewRes.data?.category_distribution || []
    if (dist.length) {
      categoryChartData.value.labels = dist.map(c => c.name)
      categoryChartData.value.datasets[0].data = dist.map(c => c.count ?? 0)
    } else {
      const categoryRes = await categoryApi.getList()
      if (categoryRes.data?.length) {
        categoryChartData.value.labels = categoryRes.data.map(c => c.name)
        categoryChartData.value.datasets[0].data = categoryRes.data.map(() => 1)
      }
    }
  } catch (error) {
    console.error('获取数据失败:', error)
  }
}

onMounted(fetchData)
</script>

<style scoped>
.dashboard {
  @apply space-y-6;
}

.welcome-section {
  @apply bg-gradient-to-r from-primary-500 to-primary-600 rounded-2xl p-6;
  @apply flex items-center justify-between text-white;
}

.welcome-title {
  @apply text-2xl font-bold mb-1;
}

.welcome-subtitle {
  @apply text-primary-100;
}

.welcome-date {
  @apply flex items-center gap-2 text-primary-100;
}

.stats-grid {
  @apply grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4;
}

.charts-section {
  @apply grid grid-cols-1 lg:grid-cols-2 gap-6;
}

.chart-card {
  @apply bg-white rounded-xl border border-gray-100;
}

.chart-header {
  @apply px-6 py-4 border-b border-gray-100;
}

.chart-title {
  @apply font-semibold text-gray-800;
}

.chart-body {
  @apply p-6 h-[300px];
}

.chart-empty {
  @apply h-full flex flex-col items-center justify-center text-gray-400;
}

.section-title {
  @apply text-lg font-semibold text-gray-800 mb-4;
}

.actions-grid {
  @apply grid grid-cols-2 md:grid-cols-4 gap-4;
}

.action-card {
  @apply bg-white rounded-xl p-5 border border-gray-100;
  @apply flex flex-col items-center gap-3;
  @apply hover:shadow-md hover:border-gray-200 transition-all;
  @apply text-gray-700 font-medium;
}
</style>
