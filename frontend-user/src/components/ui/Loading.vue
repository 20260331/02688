<template>
  <div class="loading-container" :class="{ fullscreen: fullscreen }">
    <div class="loading-spinner">
      <Loader2 class="animate-spin" />
    </div>
    <p v-if="text" class="loading-text">{{ text }}</p>
  </div>
</template>

<script setup>
import { Loader2 } from 'lucide-vue-next'

defineProps({
  text: {
    type: String,
    default: ''
  },
  fullscreen: {
    type: Boolean,
    default: false
  }
})
</script>

<style scoped>
.loading-container {
  @apply flex flex-col items-center justify-center py-12;
}

.loading-container.fullscreen {
  @apply fixed inset-0 bg-white/80 backdrop-blur-sm z-50;
}

.loading-spinner {
  @apply text-primary-500;
}

.loading-spinner svg {
  @apply w-10 h-10;
}

.loading-text {
  @apply mt-4 text-gray-500;
}
</style>
