<template>
  <div class="table-wrapper">
    <table class="table">
      <thead>
        <tr>
          <th v-for="col in columns" :key="col.key" :style="{ width: col.width }">
            {{ col.title }}
          </th>
        </tr>
      </thead>
      <tbody>
        <tr v-if="loading">
          <td :colspan="columns.length" class="text-center py-12">
            <div class="loading-spinner"></div>
            <p class="text-gray-400 mt-2">加载中...</p>
          </td>
        </tr>
        <tr v-else-if="!data || data.length === 0">
          <td :colspan="columns.length" class="text-center py-12">
            <Inbox class="w-12 h-12 text-gray-300 mx-auto" />
            <p class="text-gray-400 mt-2">{{ emptyText }}</p>
          </td>
        </tr>
        <tr v-else v-for="(row, index) in data" :key="row.id || index">
          <td v-for="col in columns" :key="col.key">
            <slot :name="col.key" :row="row" :index="index">
              {{ row[col.key] }}
            </slot>
          </td>
        </tr>
      </tbody>
    </table>
  </div>
</template>

<script setup>
import { Inbox } from 'lucide-vue-next'

defineProps({
  columns: { type: Array, required: true },
  data: { type: Array, default: () => [] },
  loading: { type: Boolean, default: false },
  emptyText: { type: String, default: '暂无数据' }
})
</script>

<style scoped>
.table-wrapper {
  @apply overflow-x-auto;
}

.table {
  @apply w-full text-left;
}

.table th {
  @apply px-4 py-3 text-sm font-semibold text-gray-600 bg-gray-50/50;
  @apply border-b border-gray-100 whitespace-nowrap;
}

.table td {
  @apply px-4 py-3 text-sm border-b border-gray-50;
}

.table tbody tr {
  @apply hover:bg-gray-50/50 transition-colors;
}

.loading-spinner {
  width: 2rem;
  height: 2rem;
  border: 4px solid #e5e7eb;
  border-top-color: #3B82F6;
  border-radius: 50%;
  animation: spin 1s linear infinite;
  margin: 0 auto;
}

@keyframes spin {
  to { transform: rotate(360deg); }
}
</style>
