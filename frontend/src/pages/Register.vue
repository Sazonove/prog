<script>
import { ref } from 'vue';
import API from '../services/api';
import { useRouter } from 'vue-router';

export default {
  name: 'Register',
  setup() {
    const username = ref('');
    const email = ref('');
    const password = ref('');
    const confirmPassword = ref('');
    const router = useRouter();

    const handleSubmit = async () => {
      if (password.value !== confirmPassword.value) {
        alert('Пароли не совпадают!');
        return;
      }

      try {
        const response = await API.post('/auth/register', {
          username: username.value,
          email: email.value,
          password: password.value,
        });
        localStorage.setItem('user', JSON.stringify(response.data.user));
        localStorage.setItem('user_id', response.data.user_id);
        window.dispatchEvent(new Event('user-updated'));
        router.push('/');
      } catch (error) {
        if (error.response && error.response.data.error) {
          alert(error.response.data.error);
        } else {
          alert('Ошибка при регистрации');
        }
      }
    };

    return {
      username,
      email,
      password,
      confirmPassword,
      handleSubmit,
    };
  },
};
</script>

<template>
  <main class="auth-container">
    <div class="auth-box">
      <h2 class="auth-title">Создайте аккаунт</h2>
      <form class="auth-form" @submit.prevent="handleSubmit">
        <div>
          <label class="form-label" for="username">Имя</label>
          <input
            v-model="username"
            class="form-input"
            id="username"
            type="text"
            placeholder="Введите ваше имя"
          />
        </div>
        <div>
          <label class="form-label" for="email">Email</label>
          <input
            v-model="email"
            class="form-input"
            id="email"
            type="email"
            placeholder="Введите ваш email"
          />
        </div>
        <div>
          <label class="form-label" for="password">Пароль</label>
          <input
            v-model="password"
            class="form-input"
            id="password"
            type="password"
            placeholder="Введите ваш пароль"
          />
        </div>
        <div>
          <label class="form-label" for="confirm-password">Подтвердите пароль</label>
          <input
            v-model="confirmPassword"
            class="form-input"
            id="confirm-password"
            type="password"
            placeholder="Подтвердите пароль"
          />
        </div>
        <button class="submit-button" type="submit">Зарегистрироваться</button>
      </form>
      <p class="auth-footer">
        Уже есть аккаунт?
        <router-link class="link-dark" to="/login">Войти</router-link>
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