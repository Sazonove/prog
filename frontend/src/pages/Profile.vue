<template>
  <main class="profile-main">
    <div class="profile-container">
      <div class="profile-header">
        <div class="profile-header-content">
          <div class="profile-user-info">
            <div class="profile-avatar" :style="{ backgroundImage: `url(${user?.avatar || '/default_avatar.jpg'})` }">
            </div>
            <div class="profile-user-text">
              <p class="user-name">{{ user?.username || 'Без имени' }}</p>
              <p class="user-joined">Присоединился {{ formatDate(user?.joined) }}</p>
            </div>
          </div>
          <button class="edit-btn" @click="openEditModal">
            <img src="/edit.png" alt="icon" class="icon-image" />
            <span>Редактировать профиль</span>
          </button>
        </div>
      </div>
      <div class="profile-content">
        <div class="tabs">
          <router-link to="/profile" :class="['tab-link', activeTab === 'progress' ? 'active' : '']">
            <p>Прогресс</p>
          </router-link>
        </div>
        <div class="tab-content">
          <section v-if="activeTab === 'progress'">
            <h2 class="section-title">HTML курс</h2>
            <div class="course-grid">
              <ProgressBar v-for="course in htmlCourses" :key="course.id" v-bind="course" />
            </div>
          </section>
          <section v-if="activeTab === 'overview' || activeTab === 'settings'">
            <h2 class="section-title">{{ activeTab.charAt(0).toUpperCase() + activeTab.slice(1) }}</h2>
            <p class="placeholder-text">This section is under development.</p>
          </section>
        </div>
      </div>
    </div>
  </main>
  <div v-if="isEditing" class="modal-overlay">
    <div class="modal">
      <h3 class="modal-title">Редактировать профиль</h3>
      <label class="modal-label">
        Имя:
        <input v-model="editedName" type="text" class="modal-input" />
      </label>
      <label class="modal-label">
        Аватар:
        <input type="file" @change="handleAvatarUpload" accept="image/*" class="modal-input" />
      </label>
      <div class="modal-actions">
        <button class="edit-btn" @click="saveProfile">Сохранить</button>
        <button class="edit-btn cancel-btn" @click="isEditing = false">Отмена</button>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, computed, onMounted, onBeforeUnmount } from 'vue';
import { useRoute } from 'vue-router';
import ProgressBar from '../components/ProgressBar.vue';
import { updateUser } from '../services/api';
import lessonsData from '../assets/lessons.json';
import { getUserProgress } from '../services/api';

export default {
  name: 'Profile',
  components: { ProgressBar },
  setup() {
    const route = useRoute();
    const user = ref(null);
    const htmlCourses = ref([]);

    const loadUser = () => {
      const storedUser = localStorage.getItem('user');
      if (storedUser) {
        try {
          user.value = JSON.parse(storedUser);
        } catch (err) {
          console.error('Ошибка чтения user из localStorage:', err);
        }
      }
    };

    const getProgressPercent = (status) => {
      switch (status) {
        case 'completed': return 100;
        case 'in_progress': return 50;
        case 'not_started':
        default:
          return 0;
      }
    };

    const loadProgress = async () => {
      if (!user.value?.email) return;
      try {
        const res = await getUserProgress(user.value.email);
        const progressData = res.data || {};
        htmlCourses.value = Object.values(lessonsData).map((lesson) => {
          const status = progressData[String(lesson.id)] || 'not_started';
          return {
            id: lesson.id,
            title: lesson.title,
            progress: getProgressPercent(status),
            completed: status === 'completed'
          };
        });
      } catch (err) {
        console.error('Ошибка загрузки прогресса:', err);
        htmlCourses.value = Object.values(lessonsData).map((lesson) => ({
          id: lesson.id,
          title: lesson.title,
          progress: 0,
          completed: false
        }));
      }
    };

    const formatDate = (isoString) => {
      if (!isoString) return '-';
      const date = new Date(isoString);
      return date.toLocaleDateString('ru-RU', {
        day: 'numeric',
        month: 'long',
        year: 'numeric'
      });
    };

    const activeTab = computed(() => {
      if (route.path.includes('overview')) return 'overview';
      if (route.path.includes('settings')) return 'settings';
      return 'progress';
    });

    onMounted(() => {
      loadUser();
      loadProgress();
      window.addEventListener('user-updated', loadUser);
    });

    onBeforeUnmount(() => {
      window.removeEventListener('user-updated', loadUser);
    });

    const isEditing = ref(false);
    const editedName = ref('');
    const editedAvatar = ref('');

    const openEditModal = () => {
      editedName.value = user.value.username;
      editedAvatar.value = user.value.avatar;
      isEditing.value = true;
    };

    const saveProfile = async () => {
      try {
        const updatedData = {
          username: editedName.value,
          avatar: editedAvatar.value
        };

        const response = await updateUser(user.value.email, updatedData);
        user.value = response.data.user;

        localStorage.setItem('user', JSON.stringify(user.value));
        window.dispatchEvent(new Event('user-updated'));
        isEditing.value = false;
      } catch (err) {
        console.error('Ошибка при сохранении профиля:', err);
        alert('Ошибка при сохранении профиля');
      }
    };

    const handleAvatarUpload = (e) => {
      const file = e.target.files[0];
      if (!file) return;
      const reader = new FileReader();
      reader.onload = () => {
        editedAvatar.value = reader.result;
      };
      reader.readAsDataURL(file);
    };

    return {
      user,
      htmlCourses,
      activeTab,
      formatDate,
      isEditing,
      editedName,
      editedAvatar,
      openEditModal,
      saveProfile,
      handleAvatarUpload,
      loadProgress
    };
  }
};
</script>

<style scoped>
.profile-main {
  padding: 32px 64px;
  background-color: #f9fafb;
  display: flex;
  justify-content: center;
}

.profile-container {
  width: 100%;
  max-width: 1024px;
  display: flex;
  flex-direction: column;
}

.profile-header {
  padding: 24px;
  background: white;
  border: 1px solid #e5e7eb;
  border-radius: 16px 16px 0 0;
  box-shadow: 0 1px 2px rgba(0, 0, 0, 0.05);
}

.profile-header-content {
  display: flex;
  flex-direction: column;
  gap: 24px;
}

@media (min-width: 520px) {
  .profile-header-content {
    flex-direction: row;
    justify-content: space-between;
    align-items: center;
  }
}

.profile-user-info {
  display: flex;
  gap: 24px;
  align-items: center;
}

.profile-avatar {
  width: 112px;
  height: 112px;
  border-radius: 50%;
  background-size: cover;
  background-position: center;
  border: 4px solid white;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
}

.profile-user-text .user-name {
  color: #111827;
  font-size: 24px;
  font-weight: bold;
}

.profile-user-text .user-joined {
  color: #6b7280;
  font-size: 16px;
}

.edit-btn {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  height: 40px;
  padding: 0 16px;
  background-color: #f3f4f6;
  color: #1f2937;
  font-weight: 600;
  font-size: 14px;
  border: 1px solid #d1d5db;
  border-radius: 8px;
  cursor: pointer;
  box-shadow: 0 1px 2px rgba(0, 0, 0, 0.05);
  transition: background-color 0.2s ease;
}

.edit-btn:hover {
  background-color: #e5e7eb;
}

.profile-content {
  background: white;
  border: 1px solid #e5e7eb;
  border-top: none;
  border-radius: 0 0 16px 16px;
  box-shadow: 0 1px 2px rgba(0, 0, 0, 0.05);
}

.tabs {
  display: flex;
  gap: 24px;
  padding: 0 24px;
  border-bottom: 1px solid #e5e7eb;
}

.tab-link {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 12px 0;
  font-weight: 600;
  font-size: 14px;
  color: #6b7280;
  border-bottom: 3px solid transparent;
  text-decoration: none;
  transition: color 0.2s ease;
}

.tab-link:hover {
  color: #111827;
}

.tab-link.active {
  color: #111827;
  border-color: #111827;
}

.tab-content {
  padding: 24px;
}

.section-title {
  font-size: 20px;
  font-weight: bold;
  color: #111827;
  margin-bottom: 16px;
}

.course-grid {
  display: grid;
  grid-template-columns: 1fr;
  gap: 24px;
}

@media (min-width: 768px) {
  .course-grid {
    grid-template-columns: 1fr 1fr;
  }
}

.placeholder-text {
  color: #6b7280;
}

.modal-overlay {
  position: fixed;
  inset: 0;
  background-color: rgba(0, 0, 0, 0.4);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 1000;
}

.modal {
  background: #ffffff;
  padding: 32px;
  border-radius: 16px;
  max-width: 420px;
  width: 100%;
  box-shadow: 0 10px 25px rgba(0, 0, 0, 0.1);
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.modal-title {
  font-size: 20px;
  font-weight: bold;
  color: #111827;
  margin-bottom: 8px;
}

.modal-label {
  display: flex;
  flex-direction: column;
  font-weight: 500;
  font-size: 14px;
  color: #374151;
}

.modal-input {
  margin-top: 6px;
  padding: 10px 12px;
  border: 1px solid #d1d5db;
  border-radius: 8px;
  font-size: 14px;
  background-color: #f9fafb;
  transition: border-color 0.2s ease;
}

.modal-input:focus {
  border-color: #2563eb;
  outline: none;
  background-color: #ffffff;
}

.modal-actions {
  display: flex;
  justify-content: flex-end;
  gap: 12px;
  margin-top: 12px;
}

.cancel-btn {
  background-color: white;
  color: #374151;
  border: 1px solid #d1d5db;
}

.cancel-btn:hover {
  background-color: #f3f4f6;
}

.icon-image {
  width: 20px;
  height: 20px;
}
</style>