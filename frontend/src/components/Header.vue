<script setup>
import { ref, onMounted, onBeforeUnmount } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()
const user = ref(null)

function loadUserFromStorage() {
  const storedUser = localStorage.getItem('user')
  if (storedUser) {
    try {
      user.value = JSON.parse(storedUser)
    } catch (err) {
      console.error('Ошибка чтения user из localStorage:', err)
      localStorage.removeItem('user')
      user.value = null
    }
  } else {
    user.value = null
  }
}

onMounted(() => {
  loadUserFromStorage()
  window.addEventListener('user-updated', loadUserFromStorage)
})

onBeforeUnmount(() => {
  window.removeEventListener('user-updated', loadUserFromStorage)
})

const logout = () => {
  localStorage.removeItem('user')
  localStorage.removeItem('user_id')
  user.value = null
  router.push('/login')
}
</script>

<template>
  <header class="header">
    <router-link to="/">
      <div class="logo">
        <div class="logo-icon">
          <img src="/html.png">
        </div>
        <h1 class="logo-title">html-trainer</h1>
      </div>
    </router-link>
    <nav class="nav">
      <div v-if="user" class="user-menu">
        <div class="user-info" @click="router.push('/profile')">
          <img
            :src="user.avatar || '/default_avatar.jpg'"
            alt="avatar"
            class="avatar"
          />
          <span class="user-name">{{ user.username }}</span>
        </div>
        <button class="logout-btn" @click="logout">Выйти</button>
      </div>
      <router-link v-else class="nav-button" to="/register">
        <span class="truncate">Зарегистрироваться</span>
      </router-link>
    </nav>
  </header>
</template>

<style scoped>
.header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 16px 40px;
  background-color: white;
  border-bottom: 1px solid #e2e8f0;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.05);
  white-space: nowrap;
}

.logo {
  display: flex;
  align-items: center;
  gap: 12px;
  color: #0f172a;
}

.logo-icon {
  width: 28px;
  height: 28px;
  color: #0f172a;
}

.logo-title {
  font-size: 20px;
  font-weight: bold;
  letter-spacing: -0.015em;
}

.nav {
  display: flex;
  align-items: center;
  gap: 32px;
}

.user-menu {
  display: flex;
  align-items: center;
  gap: 16px;
}

.user-info {
  display: flex;
  align-items: center;
  gap: 8px;
  cursor: pointer;
}

.user-name {
  font-weight: 600;
  color: #334155;
}

.avatar {
  width: 32px;
  height: 32px;
  border-radius: 50%;
  object-fit: cover;
}

.logout-btn {
  background: none;
  border: none;
  color: #ef4444;
  font-size: 14px;
  cursor: pointer;
  transition: color 0.2s;
}

.logout-btn:hover {
  color: #dc2626;
}

.nav-button {
  display: flex;
  align-items: center;
  justify-content: center;
  height: 40px;
  padding: 0 20px;
  background-color: #0f172a;
  color: white;
  font-size: 14px;
  font-weight: 700;
  border-radius: 8px;
  text-decoration: none;
  box-shadow: 0 1px 2px rgba(0, 0, 0, 0.1);
  transition: background-color 0.2s ease-in-out;
  max-width: 480px;
  min-width: 84px;
  overflow: hidden;
}

.nav-button:hover {
  background-color: #1e293b;
}

.truncate {
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}
</style>