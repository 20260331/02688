<template>
  <div class="stat-card">
    <div class="stat-icon" :style="{ backgroundColor: iconBg }">
      <component :is="icon" class="w-6 h-6" :style="{ color: iconColor }" />
    </div>
    <div class="stat-content">
      <p class="stat-label">{{ label }}</p>
      <p class="stat-value">{{ formatValue }}</p>
    </div>
    <div v-if="trend !== undefined" class="stat-trend" :class="trendClass">
      <TrendingUp v-if="trend > 0" class="w-4 h-4" />
      <TrendingDown v-else-if="trend < 0" class="w-4 h-4" />
      <span>{{ Math.abs(trend) }}%</span>
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue'
import { TrendingUp, TrendingDown } from 'lucide-vue-next'

const props = defineProps({
  icon: { type: Object, required: true },
  label: { type: String, required: true },
  value: { type: [Number, String], required: true },
  iconBg: { type: String, default: '#EFF6FF' },
  iconColor: { type: String, default: '#3B82F6' },
  trend: Number
})

const formatValue = computed(() => {
  if (typeof props.value === 'number') {
    return props.value.toLocaleString()
  }
  return props.value
})

const trendClass = computed(() => ({
  'trend-up': props.trend > 0,
  'trend-down': props.trend < 0
}))
</script>

<style scoped>
.stat-card {
  @apply bg-white rounded-xl p-5 border border-gray-100;
  @apply flex items-center gap-4;
}

.stat-icon {
  @apply w-12 h-12 rounded-xl flex items-center justify-center flex-shrink-0;
}

.stat-content {
  @apply flex-1 min-w-0;
}

.stat-label {
  @apply text-sm text-gray-500 mb-1;
}

.stat-value {
  @apply text-2xl font-bold text-gray-800;
}

.stat-trend {
  @apply flex items-center gap-1 text-sm font-medium px-2 py-1 rounded-lg;
}

.trend-up {
  @apply bg-green-50 text-green-600;
}

.trend-down {
  @apply bg-red-50 text-red-600;
}
</style>
