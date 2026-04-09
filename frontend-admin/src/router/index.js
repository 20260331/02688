import { createRouter, createWebHistory } from 'vue-router'
import { useUserStore } from '@/stores/user'

const routes = [
  {
    path: '/login',
    name: 'Login',
    component: () => import('@/views/Login.vue'),
    meta: { title: '登录' }
  },
  {
    path: '/',
    redirect: '/dashboard'
  },
  {
    path: '/dashboard',
    name: 'Dashboard',
    component: () => import('@/views/Dashboard.vue'),
    meta: { title: '数据概览', requiresAuth: true }
  },
  {
    path: '/attractions',
    name: 'Attractions',
    component: () => import('@/views/Attractions.vue'),
    meta: { title: '景点管理', requiresAuth: true }
  },
  {
    path: '/categories',
    name: 'Categories',
    component: () => import('@/views/Categories.vue'),
    meta: { title: '分类管理', requiresAuth: true }
  },
  {
    path: '/users',
    name: 'Users',
    component: () => import('@/views/Users.vue'),
    meta: { title: '用户管理', requiresAuth: true }
  },
  {
    path: '/crawler',
    name: 'Crawler',
    component: () => import('@/views/Crawler.vue'),
    meta: { title: '数据爬取', requiresAuth: true }
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

router.beforeEach((to, from, next) => {
  document.title = `${to.meta.title || '管理后台'} - 旅游推荐系统`
  
  if (to.meta.requiresAuth) {
    const userStore = useUserStore()
    if (!userStore.isLoggedIn) {
      next('/login')
      return
    }
    // 检查是否是管理员
    if (userStore.userInfo?.role !== 1) {
      next('/login')
      return
    }
  }
  
  next()
})

export default router
