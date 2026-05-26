import { createRouter, createWebHistory } from 'vue-router'
import { useUserStore } from '../stores/user'

const routes = [
  {
    path: '/login',
    name: 'Login',
    component: () => import('../views/Login.vue'),
  },
  {
    path: '/register',
    name: 'Register',
    component: () => import('../views/Register.vue'),
  },
  {
    path: '/dashboard',
    name: 'Dashboard',
    component: () => import('../views/Dashboard.vue'),
    meta: { requiresAuth: true },
  },
  {
    path: '/questionnaire/create',
    name: 'QuestionnaireCreate',
    component: () => import('../views/QuestionnaireCreate.vue'),
    meta: { requiresAuth: true },
  },
  {
    path: '/questionnaire/:id',
    name: 'QuestionnaireDetail',
    component: () => import('../views/QuestionnaireDetail.vue'),
    meta: { requiresAuth: true },
  },
  {
    path: '/questionnaire/:id/response/:rid',
    name: 'ResponseDetail',
    component: () => import('../views/ResponseDetail.vue'),
    meta: { requiresAuth: true },
  },
  {
    path: '/fill/:code',
    name: 'FillQuestionnaire',
    component: () => import('../views/FillQuestionnaire.vue'),
  },
  {
    path: '/',
    redirect: '/dashboard',
  },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

router.beforeEach((to, from, next) => {
  const userStore = useUserStore()
  if (to.meta.requiresAuth && !userStore.isLoggedIn) {
    next('/login')
  } else {
    next()
  }
})

export default router
