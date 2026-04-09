import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import { authApi } from '@/api'

export const useUserStore = defineStore('user', () => {
  // 状态
  const token = ref(localStorage.getItem('token') || '')
  const userInfo = ref(JSON.parse(localStorage.getItem('userInfo') || 'null'))
  
  // 计算属性
  const isLoggedIn = computed(() => !!token.value)
  const username = computed(() => userInfo.value?.username || '')
  const avatar = computed(() => userInfo.value?.avatar || '')
  
  // 方法
  const setToken = (newToken) => {
    token.value = newToken
    localStorage.setItem('token', newToken)
  }
  
  const setUserInfo = (info) => {
    userInfo.value = info
    localStorage.setItem('userInfo', JSON.stringify(info))
  }
  
  const login = async (credentials) => {
    const res = await authApi.login(credentials)
    setToken(res.data.token)
    setUserInfo(res.data.user)
    return res
  }
  
  const register = async (data) => {
    const res = await authApi.register(data)
    return res
  }
  
  const logout = () => {
    token.value = ''
    userInfo.value = null
    localStorage.removeItem('token')
    localStorage.removeItem('userInfo')
  }
  
  const fetchProfile = async () => {
    if (!token.value) return
    try {
      const res = await authApi.getProfile()
      setUserInfo(res.data)
    } catch (error) {
      console.error('获取用户信息失败:', error)
    }
  }
  
  const updateProfile = async (data) => {
    const res = await authApi.updateProfile(data)
    setUserInfo(res.data)
    return res
  }
  
  return {
    token,
    userInfo,
    isLoggedIn,
    username,
    avatar,
    setToken,
    setUserInfo,
    login,
    register,
    logout,
    fetchProfile,
    updateProfile
  }
})
