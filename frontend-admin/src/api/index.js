import axios from 'axios'
import { useUserStore } from '@/stores/user'
import { useToastStore } from '@/stores/toast'
import router from '@/router'

const api = axios.create({
  baseURL: '/api',
  timeout: 30000,
  headers: {
    'Content-Type': 'application/json; charset=utf-8'
  }
})

api.interceptors.request.use(
  config => {
    const userStore = useUserStore()
    if (userStore.token) {
      config.headers.Authorization = `Bearer ${userStore.token}`
    }
    return config
  },
  error => Promise.reject(error)
)

api.interceptors.response.use(
  response => {
    const res = response.data
    if (res.code !== 200) {
      const toastStore = useToastStore()
      
      if (res.code === 401 || res.code === 10004 || res.code === 10005) {
        const userStore = useUserStore()
        userStore.logout()
        toastStore.error('登录已过期，请重新登录')
        router.push('/login')
        return Promise.reject(new Error(res.message))
      }
      
      toastStore.error(res.message || '请求失败')
      return Promise.reject(new Error(res.message))
    }
    return res
  },
  error => {
    const toastStore = useToastStore()
    
    if (error.response?.status === 401) {
      const userStore = useUserStore()
      userStore.logout()
      toastStore.error('登录已过期，请重新登录')
      router.push('/login')
    } else {
      toastStore.error(error.message || '网络错误')
    }
    
    return Promise.reject(error)
  }
)

// Auth API
export const authApi = {
  login: (data) => api.post('/auth/login', data),
  getProfile: () => api.get('/auth/profile')
}

// Attraction API
export const attractionApi = {
  getList: (params) => api.get('/attractions', { params }),
  getDetail: (id) => api.get(`/attractions/${id}`),
  create: (data) => api.post('/attractions', data),
  update: (id, data) => api.put(`/attractions/${id}`, data),
  delete: (id) => api.delete(`/attractions/${id}`)
}

// Category API
export const categoryApi = {
  getList: () => api.get('/categories'),
  create: (data) => api.post('/categories', data),
  update: (id, data) => api.put(`/categories/${id}`, data),
  delete: (id) => api.delete(`/categories/${id}`)
}

// Admin API
export const adminApi = {
  getUsers: (params) => api.get('/admin/users', { params }),
  updateUserStatus: (id, status) => api.put(`/admin/users/${id}/status`, { status }),
  getStatisticsOverview: () => api.get('/admin/statistics/overview'),
  getAttractionStatistics: () => api.get('/admin/statistics/attractions'),
  startCrawler: (data) => api.post('/admin/crawler/start', data),
  getCrawlerStatus: () => api.get('/admin/crawler/status'),
  getCrawlerTasks: (params) => api.get('/admin/crawler/tasks', { params })
}

export default api
