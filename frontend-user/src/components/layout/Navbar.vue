<template>
  <header class="navbar">
    <div class="navbar-container">
      <!-- Logo -->
      <router-link to="/" class="logo">
        <MapPin class="logo-icon" />
        <span class="logo-text">旅游推荐</span>
      </router-link>
      
      <!-- 导航链接 -->
      <nav class="nav-links">
        <router-link 
          v-for="item in navItems" 
          :key="item.path"
          :to="item.path"
          class="nav-link"
          :class="{ active: $route.path === item.path }"
        >
          <component :is="item.icon" class="nav-icon" />
          <span>{{ item.name }}</span>
        </router-link>
      </nav>
      
      <!-- 用户区域 -->
      <div class="user-area">
        <template v-if="userStore.isLoggedIn">
          <router-link to="/profile" class="user-info">
            <img 
              v-if="userStore.avatar" 
              :src="userStore.avatar" 
              :alt="userStore.username"
              class="user-avatar"
            />
            <div v-else class="user-avatar-placeholder">
              <User class="w-5 h-5" />
            </div>
            <span class="user-name">{{ userStore.username }}</span>
          </router-link>
          <button @click="handleLogout" class="logout-btn">
            <LogOut class="w-4 h-4" />
          </button>
        </template>
        <template v-else>
          <router-link to="/login" class="btn btn-outline btn-sm">登录</router-link>
          <router-link to="/register" class="btn btn-primary btn-sm">注册</router-link>
        </template>
      </div>
      
      <!-- 移动端菜单按钮 -->
      <button class="mobile-menu-btn" @click="isMobileMenuOpen = !isMobileMenuOpen">
        <Menu v-if="!isMobileMenuOpen" />
        <X v-else />
      </button>
    </div>
    
    <!-- 移动端菜单 -->
    <transition name="slide-down">
      <div v-if="isMobileMenuOpen" class="mobile-menu">
        <router-link 
          v-for="item in navItems" 
          :key="item.path"
          :to="item.path"
          class="mobile-nav-link"
          @click="isMobileMenuOpen = false"
        >
          <component :is="item.icon" class="nav-icon" />
          <span>{{ item.name }}</span>
        </router-link>
        <div class="mobile-user-area">
          <template v-if="userStore.isLoggedIn">
            <router-link to="/profile" class="mobile-nav-link" @click="isMobileMenuOpen = false">
              <User class="nav-icon" />
              <span>个人中心</span>
            </router-link>
            <button @click="handleLogout" class="mobile-nav-link text-red-500">
              <LogOut class="nav-icon" />
              <span>退出登录</span>
            </button>
          </template>
          <template v-else>
            <router-link to="/login" class="mobile-nav-link" @click="isMobileMenuOpen = false">
              <LogIn class="nav-icon" />
              <span>登录</span>
            </router-link>
            <router-link to="/register" class="mobile-nav-link" @click="isMobileMenuOpen = false">
              <UserPlus class="nav-icon" />
              <span>注册</span>
            </router-link>
          </template>
        </div>
      </div>
    </transition>
  </header>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useUserStore } from '@/stores/user'
import { useToastStore } from '@/stores/toast'
import { MapPin, Home, Compass, Flame, User, Menu, X, LogOut, LogIn, UserPlus } from 'lucide-vue-next'

const router = useRouter()
const userStore = useUserStore()
const toastStore = useToastStore()

const isMobileMenuOpen = ref(false)

const navItems = [
  { name: '首页', path: '/', icon: Home },
  { name: '旅游推荐', path: '/recommend', icon: Compass },
  { name: '热门景点', path: '/hot', icon: Flame },
  { name: '个人中心', path: '/profile', icon: User }
]

const handleLogout = () => {
  userStore.logout()
  toastStore.success('已退出登录')
  router.push('/')
  isMobileMenuOpen.value = false
}
</script>

<style scoped>
.navbar {
  @apply fixed top-0 left-0 right-0 z-50;
  @apply bg-white/80 backdrop-blur-md shadow-sm;
  @apply border-b border-gray-100;
}

.navbar-container {
  @apply max-w-7xl mx-auto px-4 h-16;
  @apply flex items-center justify-between;
}

.logo {
  @apply flex items-center gap-2 text-primary-600 font-bold text-xl;
  @apply transition-transform hover:scale-105;
}

.logo-icon {
  @apply w-7 h-7;
}

.logo-text {
  @apply font-display;
}

.nav-links {
  @apply hidden md:flex items-center gap-1;
}

.nav-link {
  @apply flex items-center gap-2 px-4 py-2 rounded-lg;
  @apply text-gray-600 font-medium;
  @apply transition-all duration-200;
  @apply hover:bg-primary-50 hover:text-primary-600;
}

.nav-link.active {
  @apply bg-primary-50 text-primary-600;
}

.nav-icon {
  @apply w-4 h-4;
}

.user-area {
  @apply hidden md:flex items-center gap-3;
}

.user-info {
  @apply flex items-center gap-2 px-3 py-1.5 rounded-full;
  @apply bg-gray-50 hover:bg-gray-100 transition-colors;
}

.user-avatar {
  @apply w-8 h-8 rounded-full object-cover;
}

.user-avatar-placeholder {
  @apply w-8 h-8 rounded-full bg-primary-100 text-primary-600;
  @apply flex items-center justify-center;
}

.user-name {
  @apply text-sm font-medium text-gray-700;
}

.logout-btn {
  @apply p-2 rounded-lg text-gray-400 hover:text-red-500 hover:bg-red-50;
  @apply transition-colors;
}

.btn-sm {
  @apply px-4 py-1.5 text-sm;
}

.mobile-menu-btn {
  @apply md:hidden p-2 rounded-lg text-gray-600;
  @apply hover:bg-gray-100 transition-colors;
}

.mobile-menu {
  @apply md:hidden absolute top-16 left-0 right-0;
  @apply bg-white border-b border-gray-100 shadow-lg;
  @apply p-4 space-y-1;
}

.mobile-nav-link {
  @apply flex items-center gap-3 px-4 py-3 rounded-lg;
  @apply text-gray-600 font-medium;
  @apply hover:bg-primary-50 hover:text-primary-600;
  @apply transition-colors;
}

.mobile-user-area {
  @apply border-t border-gray-100 pt-3 mt-3 space-y-1;
}

.slide-down-enter-active,
.slide-down-leave-active {
  transition: all 0.3s ease;
}

.slide-down-enter-from,
.slide-down-leave-to {
  opacity: 0;
  transform: translateY(-10px);
}
</style>
