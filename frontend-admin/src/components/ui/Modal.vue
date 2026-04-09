<template>
  <Teleport to="body">
    <Transition name="modal">
      <div v-if="modelValue" class="modal-overlay" @click.self="handleClose">
        <div :class="['modal', `modal-${size}`]">
          <div class="modal-header">
            <h3 class="modal-title">{{ title }}</h3>
            <button v-if="closable" @click="handleClose" class="modal-close">
              <X class="w-5 h-5" />
            </button>
          </div>
          
          <div class="modal-body">
            <slot />
          </div>
          
          <div v-if="$slots.footer" class="modal-footer">
            <slot name="footer" />
          </div>
        </div>
      </div>
    </Transition>
  </Teleport>
</template>

<script setup>
import { X } from 'lucide-vue-next'

const props = defineProps({
  modelValue: Boolean,
  title: { type: String, default: '' },
  size: { type: String, default: 'md' },
  closable: { type: Boolean, default: true }
})

const emit = defineEmits(['update:modelValue'])

const handleClose = () => {
  if (props.closable) {
    emit('update:modelValue', false)
  }
}
</script>

<style scoped>
.modal-overlay {
  @apply fixed inset-0 bg-black/50 backdrop-blur-sm;
  @apply flex items-center justify-center z-[100] p-4;
}

.modal {
  @apply bg-white rounded-2xl shadow-2xl max-h-[90vh] flex flex-col;
}

.modal-sm { @apply w-full max-w-md; }
.modal-md { @apply w-full max-w-lg; }
.modal-lg { @apply w-full max-w-2xl; }
.modal-xl { @apply w-full max-w-4xl; }

.modal-header {
  @apply flex items-center justify-between px-6 py-4 border-b border-gray-100;
}

.modal-title {
  @apply text-lg font-semibold text-gray-800;
}

.modal-close {
  @apply p-1 rounded-lg text-gray-400 hover:text-gray-600 hover:bg-gray-100;
  @apply transition-colors;
}

.modal-body {
  @apply px-6 py-4 overflow-y-auto;
}

.modal-footer {
  @apply flex items-center justify-end gap-3 px-6 py-4 border-t border-gray-100;
}

.modal-enter-active,
.modal-leave-active {
  @apply transition-all duration-300;
}

.modal-enter-from,
.modal-leave-to {
  @apply opacity-0;
}

.modal-enter-from .modal,
.modal-leave-to .modal {
  @apply scale-95;
}
</style>
