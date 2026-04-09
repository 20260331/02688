<template>
  <Teleport to="body">
    <div class="toast-container">
      <TransitionGroup name="toast">
        <div 
          v-for="toast in toasts" 
          :key="toast.id" 
          :class="['toast', `toast-${toast.type}`]"
        >
          <component :is="getIcon(toast.type)" class="w-5 h-5" />
          <span>{{ toast.message }}</span>
          <button @click="removeToast(toast.id)" class="toast-close">
            <X class="w-4 h-4" />
          </button>
        </div>
      </TransitionGroup>
    </div>
  </Teleport>
</template>

<script setup>
import { storeToRefs } from 'pinia'
import { useToastStore } from '@/stores/toast'
import { CheckCircle, XCircle, AlertTriangle, Info, X } from 'lucide-vue-next'

const toastStore = useToastStore()
const { toasts } = storeToRefs(toastStore)
const { removeToast } = toastStore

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
  @apply fixed top-4 right-4 z-[9999] flex flex-col gap-3;
}

.toast {
  @apply flex items-center gap-3 px-4 py-3 rounded-lg shadow-lg;
  @apply text-sm font-medium min-w-[280px] max-w-md;
}

.toast-success {
  @apply bg-green-50 text-green-700 border border-green-200;
}

.toast-error {
  @apply bg-red-50 text-red-700 border border-red-200;
}

.toast-warning {
  @apply bg-amber-50 text-amber-700 border border-amber-200;
}

.toast-info {
  @apply bg-blue-50 text-blue-700 border border-blue-200;
}

.toast-close {
  @apply ml-auto p-1 rounded hover:bg-black/5 transition-colors;
}
</style>
