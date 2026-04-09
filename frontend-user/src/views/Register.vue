<template>
  <div class="auth-page">
    <div class="auth-container">
      <div class="auth-card animate-scale-in">
        <div class="auth-header">
          <div class="logo">
            <MapPin class="w-8 h-8" />
          </div>
          <h1>创建账户</h1>
          <p>加入我们，开启精彩旅程</p>
        </div>
        
        <form @submit.prevent="handleRegister" class="auth-form">
          <div class="form-group">
            <label>用户名</label>
            <div class="input-wrapper">
              <User class="input-icon" />
              <input 
                v-model="form.username"
                type="text"
                class="w-full px-4 py-3 pl-10 rounded-lg border border-gray-200 focus:outline-none focus:border-primary-500 focus:ring-2 focus:ring-primary-500/20 transition-all"
                placeholder="4-20个字符，字母数字下划线"
                required
              />
            </div>
          </div>
          
          <div class="form-group">
            <label>邮箱</label>
            <div class="input-wrapper">
              <Mail class="input-icon" />
              <input 
                v-model="form.email"
                type="email"
                class="w-full px-4 py-3 pl-10 rounded-lg border border-gray-200 focus:outline-none focus:border-primary-500 focus:ring-2 focus:ring-primary-500/20 transition-all"
                placeholder="请输入邮箱地址"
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
                placeholder="6-20个字符"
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
          
          <div class="form-group">
            <label>确认密码</label>
            <div class="input-wrapper">
              <Lock class="input-icon" />
              <input 
                v-model="form.confirmPassword"
                :type="showPassword ? 'text' : 'password'"
                class="w-full px-4 py-3 pl-10 rounded-lg border border-gray-200 focus:outline-none focus:border-primary-500 focus:ring-2 focus:ring-primary-500/20 transition-all"
                placeholder="请再次输入密码"
                required
              />
            </div>
          </div>
          
          <button 
            type="submit" 
            :disabled="loading"
            class="btn btn-primary w-full py-3"
          >
            <Loader2 v-if="loading" class="w-5 h-5 animate-spin mr-2" />
            {{ loading ? '注册中...' : '注册' }}
          </button>
        </form>
        
        <div class="auth-footer">
          <p>
            已有账户？
            <router-link to="/login" class="link">立即登录</router-link>
          </p>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue'
import { useRouter } from 'vue-router'
import { useUserStore } from '@/stores/user'
import { useToastStore } from '@/stores/toast'
import { MapPin, User, Mail, Lock, Eye, EyeOff, Loader2 } from 'lucide-vue-next'

const router = useRouter()
const userStore = useUserStore()
const toastStore = useToastStore()

const loading = ref(false)
const showPassword = ref(false)
const form = reactive({
  username: '',
  email: '',
  password: '',
  confirmPassword: ''
})

const handleRegister = async () => {
  if (!form.username || !form.password) {
    toastStore.warning('请填写完整信息')
    return
  }
  
  if (form.password !== form.confirmPassword) {
    toastStore.warning('两次输入的密码不一致')
    return
  }
  
  if (form.password.length < 6) {
    toastStore.warning('密码长度至少6位')
    return
  }
  
  loading.value = true
  try {
    await userStore.register({
      username: form.username,
      email: form.email,
      password: form.password
    })
    toastStore.success('注册成功，请登录')
    router.push('/login')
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
  @apply space-y-4;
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
