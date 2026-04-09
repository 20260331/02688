import axios from 'axios'
import { useUserStore } from '@/stores/user'
import { useToastStore } from '@/stores/toast'
import router from '@/router'

// 创建 axios 实例
const api = axios.create({
  baseURL: '/api',
  timeout: 15000,
  headers: {
    'Content-Type': 'application/json; charset=utf-8'
  }
})

// 请求拦截器
api.interceptors.request.use(
  config => {
    const userStore = useUserStore()
    if (userStore.token) {
      config.headers.Authorization = `Bearer ${userStore.token}`
    }
    return config
  },
  error => {
    return Promise.reject(error)
  }
)

// 响应拦截器
api.interceptors.response.use(
  response => {
    const res = response.data
    
    // 业务错误处理
    if (res.code !== 200) {
      const toastStore = useToastStore()
      
      // Token 过期或无效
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
    
    if (error.response) {
      const status = error.response.status
      
      if (status === 401) {
        const userStore = useUserStore()
        userStore.logout()
        toastStore.error('登录已过期，请重新登录')
        router.push('/login')
      } else if (status === 403) {
        toastStore.error('没有权限访问')
      } else if (status === 404) {
        toastStore.error('请求的资源不存在')
      } else if (status >= 500) {
        toastStore.error('服务器错误，请稍后重试')
      }
    } else if (error.message.includes('timeout')) {
      toastStore.error('请求超时，请检查网络')
    } else {
      toastStore.error('网络错误，请检查网络连接')
    }
    
    return Promise.reject(error)
  }
)

// 认证 API
export const authApi = {
  login: (data) => api.post('/auth/login', data),
  register: (data) => api.post('/auth/register', data),
  getProfile: () => api.get('/auth/profile'),
  updateProfile: (data) => api.put('/auth/profile', data),
  changePassword: (data) => api.put('/auth/password', data)
}

// 景点 API
export const attractionApi = {
  getList: (params) => api.get('/attractions', { params }),
  getDetail: (id) => api.get(`/attractions/${id}`),
  getHot: (limit = 10) => api.get('/attractions/hot', { params: { limit } }),
  getRecommend: (limit = 10) => api.get('/attractions/recommend', { params: { limit } }),
  search: (params) => api.get('/attractions/search', { params })
}

// 分类 API
export const categoryApi = {
  getList: () => api.get('/categories')
}

// 收藏 API
export const collectionApi = {
  getList: (params) => api.get('/collections', { params }),
  add: (attractionId) => api.post('/collections', { attraction_id: attractionId }),
  remove: (attractionId) => api.delete(`/collections/${attractionId}`)
}

// 行为 API
export const behaviorApi = {
  record: (data) => api.post('/behaviors', data)
}

export default api
