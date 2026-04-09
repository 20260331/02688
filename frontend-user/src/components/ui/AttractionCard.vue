<template>
  <router-link 
    :to="`/attraction/${attraction.id}`" 
    class="attraction-card"
  >
    <div class="card-image">
      <img 
        :src="attraction.cover_image" 
        :alt="attraction.name"
        loading="lazy"
        @error="handleImageError"
      />
      <div class="card-overlay">
        <span v-if="attraction.price === 0" class="price-tag free">免费</span>
        <span v-else class="price-tag">¥{{ attraction.price }}</span>
      </div>
    </div>
    
    <div class="card-content">
      <h3 class="card-title">{{ attraction.name }}</h3>
      
      <div class="card-location">
        <MapPin class="w-4 h-4" />
        <span>{{ attraction.province }} · {{ attraction.city }}</span>
      </div>
      
      <div class="card-meta">
        <div class="rating">
          <Star class="w-4 h-4 text-accent-500 fill-accent-500" />
          <span>{{ attraction.rating }}</span>
        </div>
        <div class="views">
          <Eye class="w-4 h-4" />
          <span>{{ formatViews(attraction.view_count) }}</span>
        </div>
      </div>
      
      <div v-if="attraction.category" class="card-category">
        <span class="category-tag">{{ attraction.category.name }}</span>
      </div>
    </div>
  </router-link>
</template>

<script setup>
import { MapPin, Star, Eye } from 'lucide-vue-next'

defineProps({
  attraction: {
    type: Object,
    required: true
  }
})

const formatViews = (count) => {
  if (count >= 10000) {
    return (count / 10000).toFixed(1) + '万'
  }
  return count
}

const handleImageError = (e) => {
  e.target.src = 'https://images.unsplash.com/photo-1469474968028-56623f02e42e?w=400'
}
</script>

<style scoped>
.attraction-card {
  @apply block bg-white rounded-xl overflow-hidden;
  @apply shadow-card transition-all duration-300;
  @apply hover:shadow-card-hover hover:-translate-y-1;
}

.card-image {
  @apply relative aspect-[4/3] overflow-hidden;
}

.card-image img {
  @apply w-full h-full object-cover;
  @apply transition-transform duration-500;
}

.attraction-card:hover .card-image img {
  @apply scale-110;
}

.card-overlay {
  @apply absolute top-3 right-3;
}

.price-tag {
  @apply px-3 py-1 rounded-full text-sm font-semibold;
  @apply bg-white/90 backdrop-blur-sm text-gray-800;
}

.price-tag.free {
  @apply bg-primary-500 text-white;
}

.card-content {
  @apply p-4 space-y-3;
}

.card-title {
  @apply text-lg font-semibold text-gray-800;
  @apply line-clamp-1;
}

.card-location {
  @apply flex items-center gap-1.5 text-gray-500 text-sm;
}

.card-meta {
  @apply flex items-center gap-4;
}

.rating, .views {
  @apply flex items-center gap-1 text-sm text-gray-600;
}

.card-category {
  @apply pt-2 border-t border-gray-100;
}

.category-tag {
  @apply inline-block px-2.5 py-1 rounded-full text-xs font-medium;
  @apply bg-primary-50 text-primary-600;
}
</style>
