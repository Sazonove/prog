<template>
  <div class="lesson-card">
    <div class="lesson-image-container">
      <div class="lesson-image" :style="{ backgroundImage: `url(${image})` }"></div>
    </div>
    <div class="lesson-content">
      <h4 class="lesson-title">{{ title }}</h4>
      <p class="lesson-description">{{ description }}</p>
      <router-link
        :to="link"
        :class="['lesson-button', buttonColorClass, hoverClass]"
      >
        <span class="button-text">{{ buttonText }}</span>
        <img :src="buttonIcon" alt="icon" class="button-icon-image" />
      </router-link>
    </div>
  </div>
</template>

<script>
import { defineComponent, computed } from 'vue';

export default defineComponent({
  name: 'LessonCard',
  props: {
    title: String,
    description: String,
    image: String,
    buttonText: String,
    buttonColor: String,
    buttonIcon: String,
    link: String
  },
  setup(props) {
    const buttonColorClass = computed(() => {
      if (props.buttonColor === '#10b981') return 'bg-green';
      if (props.buttonColor === '#f59e0b') return 'bg-yellow';
      if (props.buttonColor === '#D1D5DB') return 'bg-gray';
      return '';
    });

    const hoverClass = computed(() => {
      if (props.buttonColor === '#10b981') return 'hover-green';
      if (props.buttonColor === '#f59e0b') return 'hover-yellow';
      if (props.buttonColor === '#D1D5DB') return 'hover-gray';
      return '';
    });

    return {
      hoverClass,
      buttonColorClass
    };
  }
});
</script>

<style scoped>
.lesson-card {
  background-color: #ffffff;
  border-radius: 12px;
  box-shadow: 0 2px 6px rgba(0, 0, 0, 0.05);
  overflow: hidden;
  display: flex;
  flex-direction: column;
  transition: box-shadow 0.3s ease;
}

.lesson-card:hover {
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
}

.lesson-image-container {
  position: relative;
  width: 100%;
  height: 192px;
}

.lesson-image {
  width: 100%;
  height: 100%;
  background-position: center;
  background-repeat: no-repeat;
  background-size: cover;
}

.lesson-content {
  padding: 20px;
  display: flex;
  flex-direction: column;
  flex-grow: 1;
}

.lesson-title {
  font-size: 18px;
  font-weight: 600;
  color: #1f2937;
  margin-bottom: 4px;
}

.lesson-description {
  font-size: 14px;
  color: #4b5563;
  margin-bottom: 16px;
  flex-grow: 1;
}

.lesson-button {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  height: 40px;
  padding: 0 16px;
  border-radius: 8px;
  text-decoration: none;
  font-size: 14px;
  font-weight: 500;
  transition: background-color 0.2s ease;
}

.button-text {
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.button-icon-image {
  margin-left: 8px;
  width: 20px;
  height: 20px;
}

.bg-green {
  background-color: #10b981;
  color: #ffffff;
}

.bg-yellow {
  background-color: #f59e0b;
  color: #ffffff;
}

.bg-gray {
  background-color: #D1D5DB;
  color: #1f2937;
}

.hover-green:hover {
  background-color: #0e9e6e;
}

.hover-yellow:hover {
  background-color: #d97706;
}

.hover-gray:hover {
  background-color: #9ca3af;
}
</style>