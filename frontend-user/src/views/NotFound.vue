<template>
  <div class="not-found-page">
    <div class="content">
      <div class="error-code">404</div>
      <h1>页面不存在</h1>
      <p>抱歉，您访问的页面不存在或已被移除</p>
      <router-link to="/" class="btn btn-primary">
        <Home class="w-4 h-4 mr-2" />
        返回首页
      </router-link>
    </div>
  </div>
</template>

<script setup>
import { Home } from 'lucide-vue-next'
</script>

<style scoped>
.not-found-page {
  @apply min-h-screen flex items-center justify-center p-4;
  background: linear-gradient(135deg, #f0fdf4 0%, #ecfeff 50%, #f0f9ff 100%);
}

.content {
  @apply text-center;
}

.error-code {
  @apply text-9xl font-bold text-primary-200 leading-none;
}

.content h1 {
  @apply text-2xl font-bold text-gray-800 mt-4 mb-2;
}

.content p {
  @apply text-gray-500 mb-8;
}
</style>
