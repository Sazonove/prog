<template>
  <div class="progress-card">
    <div class="progress-header">
      <p class="progress-title">{{ title }}</p>
      <p :class="completed ? 'status-completed' : 'status-incomplete'">
        {{ completed ? 'Completed' : `${progress}%` }}
      </p>
    </div>
    <div class="progress-bar-background" :class="{ 'completed-bg': completed }">
      <div
        class="progress-bar-fill"
        :class="{ 'completed-fill': completed }"
        :style="{ width: `${progress}%` }"
      ></div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'ProgressBar',
  props: {
    title: {
      type: String,
      required: true
    },
    progress: {
      type: Number,
      required: true,
      validator: (value) => value >= 0 && value <= 100
    },
    completed: {
      type: Boolean,
      default: false
    }
  }
};
</script>

<style scoped>
.progress-card {
  display: flex;
  flex-direction: column;
  gap: 8px;
  padding: 16px;
  border: 1px solid #e5e7eb;
  border-radius: 12px;
  background-color: #ffffff;
  box-shadow: 0 1px 2px rgba(0, 0, 0, 0.05);
}

.progress-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 16px;
}

.progress-title {
  font-size: 16px;
  color: #111827;
  font-weight: 500;
  line-height: 1.5;
}

.status-incomplete {
  font-size: 14px;
  color: #6b7280;
  font-weight: 400;
}

.status-completed {
  font-size: 14px;
  color: #16a34a;
  font-weight: 600;
}

.progress-bar-background {
  width: 100%;
  height: 10px;
  background-color: #e5e7eb;
  border-radius: 9999px;
  overflow: hidden;
}

.progress-bar-background.completed-bg {
  background-color: #bbf7d0;
}

.progress-bar-fill {
  height: 10px;
  background-color: #111827;
  border-radius: 9999px;
  transition: width 0.3s ease;
}

.progress-bar-fill.completed-fill {
  background-color: #16a34a;
}
</style>