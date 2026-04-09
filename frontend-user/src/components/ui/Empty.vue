<template>
  <div class="empty-container">
    <div class="empty-icon">
      <component :is="icon" />
    </div>
    <h3 class="empty-title">{{ title }}</h3>
    <p v-if="description" class="empty-desc">{{ description }}</p>
    <slot name="action"></slot>
  </div>
</template>

<script setup>
import { Inbox } from 'lucide-vue-next'

defineProps({
  icon: {
    type: Object,
    default: () => Inbox
  },
  title: {
    type: String,
    default: '暂无数据'
  },
  description: {
    type: String,
    default: ''
  }
})
</script>

<style scoped>
.empty-container {
  @apply flex flex-col items-center justify-center py-16 px-4;
}

.empty-icon {
  @apply w-20 h-20 rounded-full bg-gray-100;
  @apply flex items-center justify-center text-gray-400;
  @apply mb-4;
}

.empty-icon svg {
  @apply w-10 h-10;
}

.empty-title {
  @apply text-lg font-medium text-gray-600 mb-2;
}

.empty-desc {
  @apply text-gray-400 text-sm text-center max-w-xs;
}
</style>
