<template>
  <div class="app">
    <Toast />
    
    <template v-if="isLoginPage">
      <router-view />
    </template>
    
    <template v-else>
      <Sidebar />
      <div class="main-wrapper">
        <Header />
        <main class="main-content admin-bg">
          <div class="page-container">
            <router-view v-slot="{ Component }">
              <transition name="page" mode="out-in">
                <component :is="Component" />
              </transition>
            </router-view>
          </div>
        </main>
      </div>
    </template>
  </div>
</template>

<script setup>
import { computed } from 'vue'
import { useRoute } from 'vue-router'
import Sidebar from '@/components/layout/Sidebar.vue'
import Header from '@/components/layout/Header.vue'
import Toast from '@/components/ui/Toast.vue'

const route = useRoute()

const isLoginPage = computed(() => route.path === '/login')
</script>

<style scoped>
.app {
  @apply min-h-screen w-full flex;
}

.main-wrapper {
  @apply flex-1 flex flex-col ml-[260px];
}

.main-content {
  @apply flex-1 p-4 md:p-6 mt-16 flex justify-center;
}

.page-container {
  @apply w-full max-w-[1400px] mx-auto;
}
</style>
