<template>
  <div class="toast-container">
    <TransitionGroup name="toast">
      <div 
        v-for="toast in toastStore.toasts" 
        :key="toast.id"
        :class="['toast', `toast-${toast.type}`]"
      >
        <component :is="getIcon(toast.type)" class="toast-icon" />
        <span class="toast-message">{{ toast.message }}</span>
        <button @click="toastStore.removeToast(toast.id)" class="toast-close">
          <X class="w-4 h-4" />
        </button>
      </div>
    </TransitionGroup>
  </div>
</template>

<script setup>
import { useToastStore } from '@/stores/toast'
import { CheckCircle, XCircle, AlertTriangle, Info, X } from 'lucide-vue-next'

const toastStore = useToastStore()

const getIcon = (type) => {
  const icons = {
    success: CheckCircle,
    error: XCircle,
    warning: AlertTriangle,
    info: Info
  }
  return icons[type] || Info
}
</script>

<style scoped>
.toast-container {
  @apply fixed top-20 right-4 z-[100] space-y-2;
}

.toast {
  @apply flex items-center gap-3 px-4 py-3 rounded-lg shadow-lg;
  @apply min-w-[280px] max-w-[400px];
  @apply animate-fade-in;
}

.toast-success {
  @apply bg-green-50 text-green-800 border border-green-200;
}

.toast-success .toast-icon {
  @apply text-green-500;
}

.toast-error {
  @apply bg-red-50 text-red-800 border border-red-200;
}

.toast-error .toast-icon {
  @apply text-red-500;
}

.toast-warning {
  @apply bg-yellow-50 text-yellow-800 border border-yellow-200;
}

.toast-warning .toast-icon {
  @apply text-yellow-500;
}

.toast-info {
  @apply bg-blue-50 text-blue-800 border border-blue-200;
}

.toast-info .toast-icon {
  @apply text-blue-500;
}

.toast-icon {
  @apply w-5 h-5 flex-shrink-0;
}

.toast-message {
  @apply flex-1 text-sm font-medium;
}

.toast-close {
  @apply p-1 rounded hover:bg-black/5 transition-colors;
  @apply opacity-60 hover:opacity-100;
}
</style>
