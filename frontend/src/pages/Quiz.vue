<template>
  <main class="quiz-main">
    <div class="quiz-container">
      <div class="breadcrumb">
        <router-link to="/" class="breadcrumb-link">HTML</router-link>
        <span class="breadcrumb-separator">/</span>
        <span class="breadcrumb-current">Тест</span>
      </div>
      <h2 class="quiz-title">HTML тест</h2>
      <p class="quiz-description">
        Проверьте свои знания HTML с помощью этого теста. Выберите лучший ответ на каждый вопрос.
      </p>
      <form @submit.prevent="submitQuiz">
        <div class="question-list">
          <QuizQuestion v-for="(question, index) in questions" :key="question.id" :question="question"
            :question-number="index + 1" v-model="answers[question.id]" />
        </div>
        <div class="submit-wrapper">
          <button type="submit" class="submit-btn">
            <span>Отправить на проверку</span>
          </button>
        </div>
      </form>
      <div v-if="showModal" class="modal-overlay">
        <div class="modal-content">
          <h3 class="modal-title">Результат теста</h3>
          <p class="modal-text">
            Вы правильно ответили на {{ correctAnswers }} из {{ questions.length }} вопросов.
          </p>
          <router-link to="/" class="modal-button">Вернуться на главную</router-link>
        </div>
      </div>
    </div>
  </main>
</template>

<script>
import { ref, computed, onMounted } from 'vue';
import { useRoute } from 'vue-router';
import lessons from '../assets/lessons.json';
import QuizQuestion from '../components/QuizQuestion.vue';
import { updateUserProgress } from '../services/api';

export default {
  name: 'Quiz',
  components: { QuizQuestion },
  setup() {
    const route = useRoute();
    const lessonId = computed(() => route.query.id || 1);
    const questions = ref([]);
    const answers = ref({});
    const showModal = ref(false);
    const correctAnswers = ref(0);

    onMounted(() => {
      const lesson = lessons[lessonId.value];
      if (lesson && lesson.questions) {
        questions.value = lesson.questions;
      }
    });

    const submitQuiz = async () => {
      let correctCount = 0;
      questions.value.forEach((q) => {
        const userAnswer = answers.value[q.id];
        const correctIndex = q.correctAnswer;
        if (userAnswer === q.options[correctIndex]) {
          correctCount++;
        }
      });

      correctAnswers.value = correctCount;
      showModal.value = true;

      const user = JSON.parse(localStorage.getItem('user'));
      if (!user?.email) return;

      const isPassed = correctCount === questions.value.length;
      const status = isPassed ? 'completed' : 'in_progress';

      try {
        await updateUserProgress(user.email, lessonId.value, status);
        console.log('Прогресс обновлён');
      } catch (error) {
        console.error('Ошибка при обновлении прогресса:', error);
      }
    };

    return { questions, answers, submitQuiz, showModal, correctAnswers };
  }
};
</script>

<style scoped>
.quiz-main {
  padding: 32px 24px;
  display: flex;
  justify-content: center;
}

@media (min-width: 768px) {
  .quiz-main {
    padding: 48px 40px;
  }
}

@media (min-width: 1280px) {
  .quiz-main {
    padding: 48px 80px;
  }
}

.quiz-container {
  background-color: #ffffff;
  width: 100%;
  max-width: 768px;
  border-radius: 16px;
  padding: 24px;
  box-shadow: 0 10px 20px rgba(0, 0, 0, 0.08);
}

@media (min-width: 768px) {
  .quiz-container {
    padding: 32px;
  }
}

.breadcrumb {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 8px;
  font-size: 14px;
  margin-bottom: 24px;
}

.breadcrumb-link {
  color: #2563eb;
  font-weight: 500;
  text-decoration: none;
  transition: color 0.2s ease;
}

.breadcrumb-link:hover {
  color: #1e40af;
}

.breadcrumb-separator {
  color: #6b7280;
}

.breadcrumb-current {
  color: #141414;
  font-weight: 600;
}

.quiz-title {
  color: #141414;
  font-size: 28px;
  font-weight: bold;
  line-height: 1.2;
  margin-bottom: 8px;
}

.quiz-description {
  font-size: 16px;
  color: #6b7280;
  line-height: 1.6;
  margin-bottom: 32px;
}

.question-list {
  display: flex;
  flex-direction: column;
  gap: 32px;
}

.submit-wrapper {
  display: flex;
  justify-content: flex-end;
  margin-top: 40px;
}

.submit-btn {
  background-color: #141414;
  color: white;
  font-size: 16px;
  font-weight: 600;
  padding: 12px 24px;
  border: none;
  border-radius: 8px;
  cursor: pointer;
  transition: background-color 0.2s ease;
}

.submit-btn:hover {
  background-color: #1f2937;
}

.submit-btn:focus {
  outline: 2px solid #141414;
  outline-offset: 2px;
}

.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: rgba(0, 0, 0, 0.4);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 1000;
}

.modal-content {
  background: white;
  padding: 32px;
  border-radius: 12px;
  max-width: 400px;
  width: 100%;
  text-align: center;
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.2);
}

.modal-title {
  font-size: 22px;
  font-weight: bold;
  margin-bottom: 16px;
  color: #1f2937;
}

.modal-text {
  font-size: 16px;
  color: #4b5563;
  margin-bottom: 24px;
}

.modal-button {
  display: inline-block;
  padding: 10px 20px;
  background-color: #141414;
  color: white;
  border-radius: 8px;
  text-decoration: none;
  font-weight: 600;
  transition: background-color 0.2s ease;
}

.modal-button:hover {
  background-color: #1f2937;
}
</style>