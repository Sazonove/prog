<template>
  <div>
    <h3 class="question-title">
      <span class="question-number">Вопрос {{ questionNumber }}:</span> {{ question.text }}
    </h3>
    <div class="options-wrapper">
      <label
        v-for="(option, index) in question.options"
        :key="index"
        class="option-label"
        :class="{ selected: value === option }"
      >
        <input
          v-model="value"
          :value="option"
          class="option-input"
          :name="`question${question.id}`"
          type="radio"
        />
        <span class="option-text">{{ option }}</span>
      </label>
    </div>
  </div>
</template>

<script>
import { ref, watch } from 'vue';

export default {
  name: 'QuizQuestion',
  props: {
    question: Object,
    questionNumber: Number,
    modelValue: String
  },
  emits: ['update:modelValue'],
  setup(props, { emit }) {
    const value = ref(props.modelValue);
    watch(value, (newValue) => {
      emit('update:modelValue', newValue);
    });
    watch(() => props.modelValue, (newValue) => {
      value.value = newValue;
    });
    return { value };
  }
};
</script>

<style scoped>
.question-title {
  color: #141414;
  font-size: 18px;
  font-weight: 600;
  line-height: 1.4;
  letter-spacing: -0.01em;
  margin-bottom: 16px;
}

.question-number {
  color: #2563eb;
}

.options-wrapper {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.option-label {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 16px;
  border: 1px solid #d1d5db;
  border-radius: 8px;
  cursor: pointer;
  transition: all 0.2s ease;
}

.option-label:hover {
  border-color: #3b82f6;
}

.option-label.selected {
  background-color: #eff6ff;
  border-color: #3b82f6;
}

.option-input {
  width: 20px;
  height: 20px;
  accent-color: #2563eb;
}

.option-text {
  font-size: 14px;
  font-weight: 500;
  color: #141414;
}
</style>