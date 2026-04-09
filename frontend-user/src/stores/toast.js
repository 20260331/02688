import { defineStore } from 'pinia'
import { ref } from 'vue'

export const useToastStore = defineStore('toast', () => {
  const toasts = ref([])
  let id = 0
  
  const addToast = (message, type = 'info', duration = 3000) => {
    const toastId = ++id
    toasts.value.push({
      id: toastId,
      message,
      type,
      duration
    })
    
    // 自动移除
    setTimeout(() => {
      removeToast(toastId)
    }, duration)
    
    return toastId
  }
  
  const removeToast = (toastId) => {
    const index = toasts.value.findIndex(t => t.id === toastId)
    if (index > -1) {
      toasts.value.splice(index, 1)
    }
  }
  
  const success = (message, duration) => addToast(message, 'success', duration)
  const error = (message, duration) => addToast(message, 'error', duration)
  const warning = (message, duration) => addToast(message, 'warning', duration)
  const info = (message, duration) => addToast(message, 'info', duration)
  
  return {
    toasts,
    addToast,
    removeToast,
    success,
    error,
    warning,
    info
  }
})
