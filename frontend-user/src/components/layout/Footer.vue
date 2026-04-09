<template>
  <footer class="footer">
    <div class="footer-container">
      <div class="footer-content">
        <div class="footer-brand">
          <div class="brand-logo">
            <MapPin class="w-6 h-6" />
            <span>旅游推荐</span>
          </div>
          <p class="brand-desc">发现世界之美，开启精彩旅程</p>
        </div>
        
        <div class="footer-links">
          <div class="link-group">
            <h4>快速链接</h4>
            <router-link to="/">首页</router-link>
            <router-link to="/recommend">旅游推荐</router-link>
            <router-link to="/hot">热门景点</router-link>
          </div>
          <div class="link-group">
            <h4>用户服务</h4>
            <router-link to="/profile">个人中心</router-link>
            <router-link to="/login">登录</router-link>
            <router-link to="/register">注册</router-link>
          </div>
        </div>
      </div>
      
      <div class="footer-bottom">
        <p>© {{ currentYear }} 旅游景点推荐系统. All rights reserved.</p>
      </div>
    </div>
  </footer>
</template>

<script setup>
import { computed } from 'vue'
import { MapPin } from 'lucide-vue-next'

const currentYear = computed(() => new Date().getFullYear())
</script>

<style scoped>
.footer {
  @apply bg-gray-900 text-gray-300 mt-auto;
}

.footer-container {
  @apply max-w-7xl mx-auto px-4 py-12;
}

.footer-content {
  @apply flex flex-col md:flex-row justify-between gap-8 mb-8;
}

.footer-brand {
  @apply max-w-xs;
}

.brand-logo {
  @apply flex items-center gap-2 text-white text-xl font-bold mb-3;
}

.brand-desc {
  @apply text-gray-400 text-sm;
}

.footer-links {
  @apply flex gap-16;
}

.link-group h4 {
  @apply text-white font-semibold mb-4;
}

.link-group a {
  @apply block text-gray-400 text-sm py-1.5;
  @apply hover:text-primary-400 transition-colors;
}

.footer-bottom {
  @apply border-t border-gray-800 pt-8 text-center;
}

.footer-bottom p {
  @apply text-gray-500 text-sm;
}
</style>
