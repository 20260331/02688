<template>
  <aside class="sidebar">
    <!-- Logo -->
    <div class="sidebar-header">
      <div class="logo">
        <div class="logo-icon">
          <MapPin class="w-6 h-6" />
        </div>
        <div class="logo-text">
          <span class="text-lg font-bold text-primary-600">旅游推荐</span>
          <span class="text-xs text-gray-400">管理后台</span>
        </div>
      </div>
    </div>
    
    <!-- Navigation -->
    <nav class="sidebar-nav">
      <div class="nav-section">
        <div class="nav-section-title">主菜单</div>
        <ul class="nav-list">
          <li v-for="item in menuItems" :key="item.path">
            <router-link 
              :to="item.path" 
              class="nav-item"
              :class="{ active: isActive(item.path) }"
            >
              <component :is="item.icon" class="w-5 h-5" />
              <span>{{ item.name }}</span>
            </router-link>
          </li>
        </ul>
      </div>
    </nav>
    
    <!-- Footer -->
    <div class="sidebar-footer">
      <div class="version">v1.0.0</div>
    </div>
  </aside>
</template>

<script setup>
import { useRoute } from 'vue-router'
import { 
  MapPin, 
  LayoutDashboard, 
  Mountain, 
  FolderOpen, 
  Users, 
  Download 
} from 'lucide-vue-next'

const route = useRoute()

const menuItems = [
  { name: '数据概览', path: '/dashboard', icon: LayoutDashboard },
  { name: '景点管理', path: '/attractions', icon: Mountain },
  { name: '分类管理', path: '/categories', icon: FolderOpen },
  { name: '用户管理', path: '/users', icon: Users },
  { name: '数据爬取', path: '/crawler', icon: Download }
]

const isActive = (path) => route.path === path
</script>

<style scoped>
.sidebar {
  @apply fixed left-0 top-0 bottom-0 w-[260px] bg-white border-r border-gray-100;
  @apply flex flex-col z-50;
}

.sidebar-header {
  @apply h-16 px-5 flex items-center border-b border-gray-100;
}

.logo {
  @apply flex items-center gap-3;
}

.logo-icon {
  @apply w-10 h-10 rounded-xl flex items-center justify-center;
  @apply bg-gradient-to-br from-primary-500 to-primary-600 text-white;
}

.logo-text {
  @apply flex flex-col leading-tight;
}

.sidebar-nav {
  @apply flex-1 py-4 overflow-y-auto;
}

.nav-section {
  @apply px-3;
}

.nav-section-title {
  @apply px-3 py-2 text-xs font-medium text-gray-400 uppercase tracking-wider;
}

.nav-list {
  @apply space-y-1;
}

.nav-item {
  @apply flex items-center gap-3 px-3 py-2.5 rounded-lg;
  @apply text-gray-600 font-medium text-sm;
  @apply transition-all duration-200;
  @apply hover:bg-gray-50 hover:text-gray-900;
}

.nav-item.active {
  @apply bg-primary-50 text-primary-600;
}

.nav-item.active:hover {
  @apply bg-primary-100;
}

.sidebar-footer {
  @apply px-5 py-4 border-t border-gray-100;
}

.version {
  @apply text-xs text-gray-400 text-center;
}
</style>
