<template>
  <div class="pagination" v-if="total > 0">
    <span class="pagination-info">
      共 {{ total }} 条记录
    </span>
    
    <div class="pagination-buttons">
      <button 
        class="page-btn" 
        :disabled="currentPage <= 1"
        @click="changePage(currentPage - 1)"
      >
        <ChevronLeft class="w-4 h-4" />
      </button>
      
      <template v-for="page in displayPages" :key="page">
        <span v-if="page === '...'" class="page-ellipsis">...</span>
        <button 
          v-else
          :class="['page-btn', { active: page === currentPage }]"
          @click="changePage(page)"
        >
          {{ page }}
        </button>
      </template>
      
      <button 
        class="page-btn" 
        :disabled="currentPage >= totalPages"
        @click="changePage(currentPage + 1)"
      >
        <ChevronRight class="w-4 h-4" />
      </button>
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue'
import { ChevronLeft, ChevronRight } from 'lucide-vue-next'

const props = defineProps({
  total: { type: Number, default: 0 },
  currentPage: { type: Number, default: 1 },
  pageSize: { type: Number, default: 10 }
})

const emit = defineEmits(['change'])

const totalPages = computed(() => Math.ceil(props.total / props.pageSize))

const displayPages = computed(() => {
  const pages = []
  const total = totalPages.value
  const current = props.currentPage
  
  if (total <= 7) {
    for (let i = 1; i <= total; i++) pages.push(i)
  } else {
    if (current <= 3) {
      pages.push(1, 2, 3, 4, '...', total)
    } else if (current >= total - 2) {
      pages.push(1, '...', total - 3, total - 2, total - 1, total)
    } else {
      pages.push(1, '...', current - 1, current, current + 1, '...', total)
    }
  }
  
  return pages
})

const changePage = (page) => {
  if (page >= 1 && page <= totalPages.value && page !== props.currentPage) {
    emit('change', page)
  }
}
</script>

<style scoped>
.pagination {
  @apply flex items-center justify-between py-4;
}

.pagination-info {
  @apply text-sm text-gray-500;
}

.pagination-buttons {
  @apply flex items-center gap-1;
}

.page-btn {
  @apply w-8 h-8 flex items-center justify-center rounded-lg;
  @apply text-sm font-medium text-gray-600;
  @apply hover:bg-gray-100 transition-colors;
  @apply disabled:opacity-50 disabled:cursor-not-allowed;
}

.page-btn.active {
  @apply bg-primary-500 text-white hover:bg-primary-600;
}

.page-ellipsis {
  @apply px-2 text-gray-400;
}
</style>
