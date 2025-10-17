<script>
import { ref, onMounted, watch } from 'vue';
import { useRoute, useRouter } from 'vue-router';
import CodeEditor from '../components/CodeEditor.vue';
import lessonsData from '../assets/lessons.json';

export default {
  name: 'LessonView',
  components: { CodeEditor },
  setup() {
    const route = useRoute();
    const lessonId = ref(route.params.id);
    const lesson = ref(null);
    const lessonCode = ref('<!-- Your HTML code goes here -->\n<h1>Hello World!</h1>');
    const loading = ref(true);
    const router = useRouter()

    const loadLesson = () => {
      loading.value = true;
      const current = lessonsData[lessonId.value];
      if (current) {
        lesson.value = current;
        lessonCode.value = current.initialCode || lessonCode.value;
      } else {
        lesson.value = null;
      }
      loading.value = false;
    };

    onMounted(() => {
      loadLesson();
    });

    watch(() => route.params.id, (newId) => {
      lessonId.value = newId;
      loadLesson();
    });

    const submitCode = () => {
      console.log('Submitted code:', lessonCode.value);
    };

    const goToQuiz = () => {
      router.push({ name: 'Quiz', query: { id: lessonId.value } });
    };

    return { lesson, lessonCode, submitCode, loading, goToQuiz };
  },
};
</script>

<template>
  <main class="lesson-view">
    <div v-if="loading">Загрузка...</div>
    <div v-else-if="!lesson">Урок не найден</div>
    <div v-else class="lesson-content">
      <div class="lesson-card">
        <div class="lesson-breadcrumbs">
          <router-link class="breadcrumb-link" to="/">HTML</router-link>
          <span class="breadcrumb-separator">/</span>
          <span class="breadcrumb-current">{{ lesson.title }}</span>
        </div>
        <div class="lesson-header">
          <h1 class="lesson-title">{{ lesson.title }}</h1>
          <p class="lesson-description">{{ lesson.description }}</p>
        </div>
        <div class="lesson-body">
          <h2 class="section-title">Содержание урока</h2>
          <div class="section-text">
            <pre class="section-text">{{ lesson.content }}</pre>
          </div>
        </div>
        <CodeEditor v-model:code="lessonCode" @submit="submitCode" />
        <div class="lesson-footer">
          <button class="to-quiz-btn" @click="goToQuiz">Пройти тест</button>
        </div>
      </div>
      <div class="lesson-preview">
        <h2 class="section-title">Живой просмотр</h2>
        <p class="section-text">Эта область отображает визуализированный вывод вашего HTML-кода в реальном времени. Экспериментируйте с различными тегами и атрибутами, чтобы увидеть результаты.
        </p>
        <div class="preview-container">
          <div class="preview-header">
            <span class="preview-title">Предварительный просмотр в браузере</span>
            <div class="preview-indicators">
              <div class="indicator red"></div>
              <div class="indicator yellow"></div>
              <div class="indicator green"></div>
            </div>
          </div>
          <div class="preview-body">
            <div class="preview-frame-wrapper">
              <iframe class="preview-frame" :srcdoc="lessonCode" title="HTML Preview"></iframe>
            </div>
          </div>
        </div>
      </div>
    </div>
  </main>
</template>

<style scoped>
.lesson-view {
  display: flex;
  flex: 1;
  background-color: #f9fafb;
  padding: 32px;
}

.lesson-content {
  display: grid;
  grid-template-columns: 1fr;
  gap: 32px;
  width: 100%;
}

@media (min-width: 1024px) {
  .lesson-content {
    grid-template-columns: 1fr 1fr;
  }
}

.lesson-card,
.lesson-preview {
  display: flex;
  flex-direction: column;
  gap: 24px;
  background-color: white;
  padding: 24px;
  border-radius: 16px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
}

.lesson-breadcrumbs {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 8px;
  font-size: 14px;
}

.breadcrumb-link {
  color: #6b7280;
  text-decoration: none;
}

.breadcrumb-link:hover {
  color: #3b82f6;
}

.breadcrumb-separator {
  color: #9ca3af;
}

.breadcrumb-current {
  color: #141414;
  font-weight: 500;
}

.lesson-title {
  font-size: 28px;
  font-weight: 700;
  color: #141414;
}

.lesson-description {
  font-size: 16px;
  font-weight: 400;
  color: #4b5563;
  line-height: 1.6;
}

.section-title {
  font-size: 20px;
  font-weight: 600;
  color: #141414;
  margin-bottom: 12px;
}

.section-text {
  font-size: 16px;
  font-weight: 400;
  color: #4b5563;
  line-height: 1.6;
  white-space: pre-wrap;
  font-family: inherit;
  border-radius: 6px;
}

.lesson-body {
  border-top: 1px solid #e5e7eb;
  padding-top: 24px;
}

.preview-container {
  display: flex;
  flex-direction: column;
  background-color: #f9fafb;
  border: 1px solid #e5e7eb;
  border-radius: 12px;
  min-height: 300px;
  overflow: auto;
}

@media (min-width: 1024px) {
  .preview-container {
    min-height: calc(100vh - 300px);
  }
}

.preview-header {
  background-color: #e5e7eb;
  padding: 8px 16px;
  border-bottom: 1px solid #d1d5db;
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.preview-title {
  font-size: 14px;
  font-weight: 500;
  color: #374151;
}

.preview-indicators {
  display: flex;
  gap: 4px;
}

.indicator {
  width: 12px;
  height: 12px;
  border-radius: 50%;
}

.indicator.red {
  background-color: #ef4444;
}

.indicator.yellow {
  background-color: #facc15;
}

.indicator.green {
  background-color: #22c55e;
}

.preview-body {
  padding: 16px;
  flex: 1;
}

.preview-frame-wrapper {
  width: 100%;
  height: 100%;
  background: white;
  border-radius: 8px;
}

.preview-frame {
  width: 100%;
  height: 100%;
  border: none;
}

.to-quiz-btn {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 100%;
  min-width: 120px;
  height: 44px;
  padding: 0 24px;
  background-color: #141414;
  color: white;
  font-size: 14px;
  font-weight: 600;
  border-radius: 8px;
  border: none;
  cursor: pointer;
  transition: background-color 0.2s ease-in-out;
}

.to-quiz-btn:hover {
  background-color: #333333;
}

.to-quiz-btn:focus {
  outline: none;
  box-shadow: 0 0 0 2px #14141433;
}
</style>