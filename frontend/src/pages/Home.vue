<script>
import { ref, onMounted } from 'vue';
import lessonsData from '../assets/lessons.json';
import { getUserProgress } from '../services/api';
import LessonCard from '../components/LessonCard.vue';

export default {
  name: 'Home',
  components: {
    LessonCard
  },
  setup() {
    const lessons = ref(Object.values(lessonsData));
    const user = JSON.parse(localStorage.getItem('user'));
    const statusColors = {
      completed: {
        buttonColor: '#10b981',
        buttonText: 'Пройден',
        buttonIcon: '/check.png'
      },
      in_progress: {
        buttonColor: '#f59e0b',
        buttonText: 'В процессе',
        buttonIcon: '/hourglass.png'
      },
      not_started: {
        buttonColor: '#D1D5DB',
        buttonText: 'Начать',
        buttonIcon: '/play.png'
      }
    };

    const applyProgressToLessons = (progressData) => {
      lessons.value = lessons.value.map((lesson) => {
        const status = progressData[String(lesson.id)] || 'not_started';
        const { buttonColor, buttonText, buttonIcon } = statusColors[status];
        return {
          ...lesson,
          status,
          buttonColor,
          buttonText,
          buttonIcon,
          link: `/lesson/${lesson.id}`
        };
      });
    };

    const loadProgress = async () => {
      if (!user?.email) return;
      try {
        const res = await getUserProgress(user.email);
        const progressData = res.data || {};
        applyProgressToLessons(progressData);
      } catch (err) {
        console.error('Ошибка загрузки прогресса:', err);
        applyProgressToLessons({});
      }
    };

    onMounted(() => {
      loadProgress();
    });

    return { lessons };
  }
};
</script>

<template>
  <main class="main-container">
    <div class="layout-content-container">
      <div class="header-section">
        <div class="header-text">
          <h1 class="page-title">HTML Уроки</h1>
          <p class="page-description">
            Изучите множество уроков HTML, разработанных для улучшения ваших навыков веб-разработки. Каждый урок включает интерактивные упражнения и тесты для закрепления вашего обучения.
          </p>
        </div>
      </div>
      <div class="section-heading">
        <h3 class="section-title">Доступные уроки</h3>
      </div>
      <div class="lessons-grid">
        <LessonCard
          v-for="lesson in lessons"
          :key="lesson.id"
          :title="lesson.title"
          :description="lesson.description"
          :image="lesson.image"
          :button-text="lesson.buttonText"
          :button-color="lesson.buttonColor"
          :button-icon="lesson.buttonIcon"
          :link="`/lesson/${lesson.id}`"
        />
      </div>
    </div>
  </main>
</template>

<style scoped>
.main-container {
  padding: 2rem 1rem;
  display: flex;
  justify-content: center;
  flex: 1;
}

.layout-content-container {
  max-width: 1280px;
  width: 100%;
  display: flex;
  flex-direction: column;
}

.header-section {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: center;
  gap: 1rem;
  padding: 1rem;
  margin-bottom: 1.5rem;
  border-bottom: 1px solid #e5e7eb;
  padding-bottom: 1.5rem;
}

.header-text {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
}

.page-title {
  color: #111827;
  font-size: 2rem;
  font-weight: bold;
  line-height: 1.25;
}

@media (min-width: 768px) {
  .page-title {
    font-size: 2.25rem;
  }
}

.page-description {
  color: #4b5563;
  font-size: 0.875rem;
  line-height: 1.5;
  max-width: 42rem;
}

@media (min-width: 768px) {
  .page-description {
    font-size: 1rem;
  }
}

.section-heading {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 1rem;
  padding-bottom: 0.75rem;
  padding-top: 1rem;
}

.section-title {
  font-size: 1.25rem;
  font-weight: 600;
  color: #1f2937;
  letter-spacing: -0.015em;
}

.lessons-grid {
  display: grid;
  grid-template-columns: 1fr;
  gap: 1.5rem;
  padding: 1rem;
}

@media (min-width: 768px) {
  .lessons-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}
</style>