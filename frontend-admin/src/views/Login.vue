<template>
  <div class="login-page">
    <!-- 背景装饰 -->
    <div class="bg-decoration">
      <div class="circle circle-1"></div>
      <div class="circle circle-2"></div>
      <div class="circle circle-3"></div>
    </div>
    
    <!-- 登录卡片 -->
    <div class="login-card">
      <div class="login-header">
        <div class="logo">
          <div class="logo-icon">
            <MapPin class="w-8 h-8" />
          </div>
        </div>
        <h1 class="login-title">旅游景点推荐系统</h1>
        <p class="login-subtitle">管理后台登录</p>
      </div>
      
      <form @submit.prevent="handleLogin" class="login-form">
        <div class="form-group">
          <label class="form-label">用户名</label>
          <div class="input-wrapper">
            <User class="input-icon" />
            <input 
              v-model="form.username" 
              type="text" 
              class="input" 
              placeholder="请输入管理员账号"
              required
            />
          </div>
        </div>
        
        <div class="form-group">
          <label class="form-label">密码</label>
          <div class="input-wrapper">
            <Lock class="input-icon" />
            <input 
              v-model="form.password" 
              :type="showPassword ? 'text' : 'password'" 
              class="input" 
              placeholder="请输入密码"
              required
            />
            <button 
              type="button" 
              class="password-toggle"
              @click="showPassword = !showPassword"
            >
              <Eye v-if="showPassword" class="w-5 h-5" />
              <EyeOff v-else class="w-5 h-5" />
            </button>
          </div>
        </div>
        
        <button type="submit" class="login-btn" :disabled="loading">
          <span v-if="loading" class="loading-spinner"></span>
          <span v-else>登 录</span>
        </button>
      </form>
      
    </div>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue'
import { useRouter } from 'vue-router'
import { MapPin, User, Lock, Eye, EyeOff } from 'lucide-vue-next'
import { useUserStore } from '@/stores/user'
import { useToastStore } from '@/stores/toast'

const router = useRouter()
const userStore = useUserStore()
const toastStore = useToastStore()

const form = reactive({
  username: '',
  password: ''
})
const showPassword = ref(false)
const loading = ref(false)

const handleLogin = async () => {
  if (!form.username || !form.password) {
    toastStore.warning('请输入用户名和密码')
    return
  }
  
  loading.value = true
  
  try {
    await userStore.login(form)
    toastStore.success('登录成功')
    router.push('/dashboard')
  } catch (error) {
    toastStore.error(error.message || '登录失败')
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.login-page {
  @apply min-h-screen w-full min-w-full flex items-center justify-center p-4;
  @apply bg-gradient-to-br from-primary-50 via-white to-blue-50;
  position: relative;
  overflow: hidden;
  box-sizing: border-box;
}

.bg-decoration {
  @apply absolute inset-0 pointer-events-none;
}

.circle {
  @apply absolute rounded-full;
  background: linear-gradient(135deg, rgba(59, 130, 246, 0.1), rgba(139, 92, 246, 0.1));
}

.circle-1 {
  width: 400px;
  height: 400px;
  top: -100px;
  right: -100px;
}

.circle-2 {
  width: 300px;
  height: 300px;
  bottom: -50px;
  left: -50px;
}

.circle-3 {
  width: 200px;
  height: 200px;
  top: 50%;
  left: 10%;
  opacity: 0.5;
}

.login-card {
  @apply bg-white rounded-2xl shadow-xl p-8 w-full max-w-md;
  @apply relative z-10;
}

.login-header {
  @apply text-center mb-8;
}

.logo {
  @apply flex justify-center mb-4;
}

.logo-icon {
  @apply w-16 h-16 rounded-2xl flex items-center justify-center;
  @apply bg-gradient-to-br from-primary-500 to-primary-600 text-white;
  @apply shadow-lg shadow-primary-500/30;
}

.login-title {
  @apply text-2xl font-bold text-gray-800 mb-1;
}

.login-subtitle {
  @apply text-gray-500;
}

.login-form {
  @apply space-y-5;
}

.form-group {
  @apply space-y-2;
}

.form-label {
  @apply block text-sm font-medium text-gray-700;
}

.input-wrapper {
  @apply relative;
}

.input-icon {
  @apply absolute left-4 top-1/2 -translate-y-1/2 w-5 h-5 text-gray-400;
}

.input {
  width: 100%;
  padding: 0.75rem 1rem 0.75rem 3rem;
  border-radius: 0.75rem;
  border: 1px solid #e5e7eb;
  transition: all 0.2s;
}

.input:focus {
  outline: none;
  border-color: #3B82F6;
  box-shadow: 0 0 0 2px rgba(59, 130, 246, 0.2);
}

.password-toggle {
  @apply absolute right-4 top-1/2 -translate-y-1/2 text-gray-400;
  @apply hover:text-gray-600 transition-colors;
}

.login-btn {
  @apply w-full py-3 rounded-xl font-semibold text-white;
  @apply bg-gradient-to-r from-primary-500 to-primary-600;
  @apply hover:from-primary-600 hover:to-primary-700;
  @apply focus:outline-none focus:ring-2 focus:ring-primary-500 focus:ring-offset-2;
  @apply transition-all duration-200 shadow-lg shadow-primary-500/30;
  @apply disabled:opacity-60 disabled:cursor-not-allowed;
  @apply flex items-center justify-center gap-2;
}

.loading-spinner {
  width: 1.25rem;
  height: 1.25rem;
  border: 2px solid rgba(255, 255, 255, 0.3);
  border-top-color: white;
  border-radius: 50%;
  animation: spin 1s linear infinite;
}

@keyframes spin {
  to { transform: rotate(360deg); }
}

</style>
