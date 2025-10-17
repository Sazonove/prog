<script>
import { ref } from 'vue';
import API from '../services/api.js';
import { useRouter } from 'vue-router';

export default {
  name: 'Login',
  setup() {
    const username = ref('');
    const password = ref('');
    const error = ref('');
    const success = ref('');
    const router = useRouter();

    const handleSubmit = async () => {
      error.value = '';
      success.value = '';
      try {
        const response = await API.post('/auth/login', {
          email: username.value,
          password: password.value,
        });
        success.value = response.data.message || 'Успешный вход!';
        localStorage.setItem('user', JSON.stringify(response.data.user));
        localStorage.setItem('user_id', response.data.user_id);
        window.dispatchEvent(new Event('user-updated'));
        router.push('/');
      } catch (err) {
        if (err.response?.data?.error) {
          error.value = err.response.data.error;
        } else {
          error.value = 'Ошибка сети или провайдера';
        }
      }
    };

    return {
      username,
      password,
      handleSubmit,
      error,
      success
    };
  },
};
</script>

<template>
  <main class="auth-container">
    <div class="auth-box">
      <h2 class="auth-title">Добро пожаловать</h2>
      <form class="auth-form" @submit.prevent="handleSubmit">
        <div>
          <label class="form-label" for="username">Никнейм или Email</label>
          <input
            v-model="username"
            class="form-input"
            id="username"
            type="text"
            placeholder="Никнейм или Email"
          />
        </div>
        <div>
          <label class="form-label" for="password">Пароль</label>
          <input
            v-model="password"
            class="form-input"
            id="password"
            type="password"
            placeholder="Введите пароль"
          />
        </div>
        <button class="submit-button" type="submit">Войти</button>
      </form>
      <p class="auth-footer">
        Нет аккаунта?
        <router-link class="link-dark" to="/register">Зарегистрироваться</router-link>
      </p>
    </div>
  </main>
</template>

<style scoped>
.auth-container {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 80vh;
  padding: 2rem;
}

.auth-box {
  background: white;
  padding: 2rem;
  border-radius: 12px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
  width: 100%;
  max-width: 400px;
}

.auth-title {
  font-size: 1.5rem;
  font-weight: bold;
  margin-bottom: 1.5rem;
  text-align: center;
}

.auth-form {
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

.form-label {
  display: block;
  margin-bottom: 0.5rem;
  font-weight: 500;
}

.form-input {
  width: 100%;
  padding: 0.75rem;
  border: 1px solid #d1d5db;
  border-radius: 6px;
  font-size: 1rem;
}

.submit-button {
  background-color: #111827;
  color: white;
  padding: 0.75rem;
  border: none;
  border-radius: 6px;
  font-size: 1rem;
  font-weight: 600;
  cursor: pointer;
  transition: background-color 0.2s;
}

.submit-button:hover {
  background-color: #374151;
}

.auth-footer {
  margin-top: 1rem;
  text-align: center;
}

.link-dark {
  color: #111827;
  font-weight: 500;
}
</style>