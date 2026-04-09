<template>
  <div class="auth-page">
    <div class="auth-container">
      <div class="auth-card animate-scale-in">
        <div class="auth-header">
          <div class="logo">
            <MapPin class="w-8 h-8" />
          </div>
          <h1>欢迎回来</h1>
          <p>登录您的账户继续探索</p>
        </div>
        
        <form @submit.prevent="handleLogin" class="auth-form">
          <div class="form-group">
            <label>用户名</label>
            <div class="input-wrapper">
              <User class="input-icon" />
              <input 
                v-model="form.username"
                type="text"
                class="w-full px-4 py-3 pl-10 rounded-lg border border-gray-200 focus:outline-none focus:border-primary-500 focus:ring-2 focus:ring-primary-500/20 transition-all"
                placeholder="请输入用户名"
                required
              />
            </div>
          </div>
          
          <div class="form-group">
            <label>密码</label>
            <div class="input-wrapper">
              <Lock class="input-icon" />
              <input 
                v-model="form.password"
                :type="showPassword ? 'text' : 'password'"
                class="w-full px-4 py-3 pl-10 pr-10 rounded-lg border border-gray-200 focus:outline-none focus:border-primary-500 focus:ring-2 focus:ring-primary-500/20 transition-all"
                placeholder="请输入密码"
                required
              />
              <button 
                type="button"
                @click="showPassword = !showPassword"
                class="password-toggle"
              >
                <Eye v-if="showPassword" class="w-4 h-4" />
                <EyeOff v-else class="w-4 h-4" />
              </button>
            </div>
          </div>
          
          <button 
            type="submit" 
            :disabled="loading"
            class="btn btn-primary w-full py-3"
          >
            <Loader2 v-if="loading" class="w-5 h-5 animate-spin mr-2" />
            {{ loading ? '登录中...' : '登录' }}
          </button>
        </form>
        
        <div class="auth-footer">
          <p>
            还没有账户？
            <router-link to="/register" class="link">立即注册</router-link>
          </p>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { useUserStore } from '@/stores/user'
import { useToastStore } from '@/stores/toast'
import { MapPin, User, Lock, Eye, EyeOff, Loader2 } from 'lucide-vue-next'

const router = useRouter()
const route = useRoute()
const userStore = useUserStore()
const toastStore = useToastStore()

const loading = ref(false)
const showPassword = ref(false)
const form = reactive({
  username: '',
  password: ''
})

const handleLogin = async () => {
  if (!form.username || !form.password) {
    toastStore.warning('请填写完整信息')
    return
  }
  
  loading.value = true
  try {
    await userStore.login(form)
    toastStore.success('登录成功')
    
    // 跳转到之前的页面或首页
    const redirect = route.query.redirect || '/'
    router.push(redirect)
  } catch (error) {
    // 错误已在拦截器中处理
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.auth-page {
  @apply min-h-screen flex items-center justify-center p-4;
  background: linear-gradient(135deg, #10B981 0%, #3B82F6 50%, #8B5CF6 100%);
}

.auth-container {
  @apply w-full max-w-md;
}

.auth-card {
  @apply bg-white rounded-2xl shadow-xl p-8;
}

.auth-header {
  @apply text-center mb-8;
}

.logo {
  @apply w-16 h-16 mx-auto mb-4 rounded-2xl;
  @apply bg-gradient-to-br from-primary-500 to-secondary-500;
  @apply flex items-center justify-center text-white;
}

.auth-header h1 {
  @apply text-2xl font-bold text-gray-800 mb-2;
}

.auth-header p {
  @apply text-gray-500;
}

.auth-form {
  @apply space-y-5;
}

.form-group {
  @apply space-y-1;
}

.form-group label {
  @apply block text-sm font-medium text-gray-700;
}

.input-wrapper {
  @apply relative;
}

.input-icon {
  @apply absolute left-3 top-1/2 -translate-y-1/2 w-5 h-5 text-gray-400;
}

.password-toggle {
  @apply absolute right-3 top-1/2 -translate-y-1/2 text-gray-400;
  @apply hover:text-gray-600;
}

.auth-footer {
  @apply mt-6 text-center text-gray-600;
}

.link {
  @apply text-primary-600 font-medium hover:text-primary-700;
}
</style>
