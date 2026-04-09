<template>
  <header class="header">
    <div class="header-left">
      <h1 class="page-title">{{ pageTitle }}</h1>
    </div>
    
    <div class="header-right">
      <!-- User Menu -->
      <div class="user-menu" @click="toggleDropdown">
        <div class="user-avatar">
          {{ userInitial }}
        </div>
        <div class="user-info">
          <span class="user-name">{{ userName }}</span>
          <span class="user-role">管理员</span>
        </div>
        <ChevronDown class="w-4 h-4 text-gray-400" />
        
        <!-- Dropdown -->
        <Transition name="dropdown">
          <div v-if="showDropdown" class="dropdown-menu">
            <div class="dropdown-item" @click.stop="handleLogout">
              <LogOut class="w-4 h-4" />
              <span>退出登录</span>
            </div>
          </div>
        </Transition>
      </div>
    </div>
  </header>
</template>

<script setup>
import { ref, computed } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { ChevronDown, LogOut } from 'lucide-vue-next'
import { useUserStore } from '@/stores/user'

const route = useRoute()
const router = useRouter()
const userStore = useUserStore()

const showDropdown = ref(false)

const pageTitle = computed(() => route.meta.title || '管理后台')
const userName = computed(() => userStore.userInfo?.username || '管理员')
const userInitial = computed(() => userName.value.charAt(0).toUpperCase())

const toggleDropdown = () => {
  showDropdown.value = !showDropdown.value
}

const handleLogout = () => {
  userStore.logout()
  router.push('/login')
}

// 点击外部关闭下拉菜单
document.addEventListener('click', (e) => {
  if (!e.target.closest('.user-menu')) {
    showDropdown.value = false
  }
})
</script>

<style scoped>
.header {
  @apply fixed top-0 right-0 left-[260px] h-16 px-6;
  @apply bg-white/80 backdrop-blur-md border-b border-gray-100;
  @apply flex items-center justify-between z-40;
}

.page-title {
  @apply text-xl font-semibold text-gray-800;
}

.header-right {
  @apply flex items-center gap-4;
}

.user-menu {
  @apply relative flex items-center gap-3 px-3 py-2 rounded-lg cursor-pointer;
  @apply hover:bg-gray-50 transition-colors;
}

.user-avatar {
  @apply w-9 h-9 rounded-full flex items-center justify-center;
  @apply bg-primary-500 text-white font-semibold text-sm;
}

.user-info {
  @apply flex flex-col;
}

.user-name {
  @apply text-sm font-medium text-gray-800 leading-tight;
}

.user-role {
  @apply text-xs text-gray-400;
}

.dropdown-menu {
  @apply absolute top-full right-0 mt-2 w-48 py-2;
  @apply bg-white rounded-xl shadow-lg border border-gray-100;
}

.dropdown-item {
  @apply flex items-center gap-3 px-4 py-2.5 text-sm text-gray-600;
  @apply hover:bg-gray-50 hover:text-gray-900 cursor-pointer;
}

.dropdown-enter-active,
.dropdown-leave-active {
  @apply transition-all duration-200;
}

.dropdown-enter-from,
.dropdown-leave-to {
  @apply opacity-0 -translate-y-2;
}
</style>
