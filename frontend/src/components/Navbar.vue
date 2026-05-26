<template>
  <nav class="navbar">
    <router-link to="/dashboard" class="logo">问卷系统</router-link>
    <div class="nav-right">
      <template v-if="userStore.isLoggedIn">
        <span class="username">{{ userStore.userInfo?.username }}</span>
        <button class="btn btn-info" @click="handleLogout">退出</button>
      </template>
      <template v-else>
        <router-link to="/login" class="btn btn-primary">登录</router-link>
        <router-link to="/register" class="btn btn-success">注册</router-link>
      </template>
    </div>
  </nav>
</template>

<script setup>
import { useRouter } from 'vue-router'
import { useUserStore } from '../stores/user'

const userStore = useUserStore()
const router = useRouter()

function handleLogout() {
  userStore.logout()
  router.push('/login')
}
</script>
