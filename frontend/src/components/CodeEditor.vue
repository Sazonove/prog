<script>
import { ref, watch } from 'vue';

export default {
  name: 'CodeEditor',
  props: {
    code: String,
  },
  emits: ['update:code'],
  setup(props, { emit }) {
    const internalCode = ref(props.code);
    watch(internalCode, (newCode) => {
      emit('update:code', newCode);
    });
    watch(() => props.code, (newCode) => {
      internalCode.value = newCode;
    });
    return { code: internalCode };
  },
};
</script>

<template>
  <div class="editor-wrapper">
    <h2 class="editor-title">Редактор кода</h2>
    <div class="editor-container">
      <div class="editor-toolbar">
        <span class="editor-label">HTML код</span>
      </div>
      <textarea
        v-model="code"
        class="editor-textarea"
        placeholder="&lt;!-- Your HTML code goes here --&gt;&#10;&lt;h1&gt;Hello World!&lt;/h1&gt;"
      ></textarea>
    </div>
  </div>
</template>

<style scoped>
.editor-wrapper {
  display: flex;
  flex-direction: column;
  gap: 16px;
  flex: 1;
}

.editor-title {
  font-size: 20px;
  font-weight: 600;
  color: #141414;
}

.editor-container {
  display: flex;
  flex-direction: column;
  flex: 1;
  background-color: #f3f4f6;
  border: 1px solid #e5e7eb;
  border-radius: 8px;
  overflow: hidden;
}

.editor-toolbar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  background-color: #e5e7eb;
  padding: 8px 16px;
  border-bottom: 1px solid #d1d5db;
}

.editor-label {
  font-size: 14px;
  font-weight: 500;
  color: #374151;
}

.editor-textarea {
  flex: 1;
  width: 100%;
  min-height: 300px;
  resize: none;
  background-color: #f3f4f6;
  color: #141414;
  border: none;
  outline: none;
  padding: 16px;
  font-size: 14px;
  font-family: monospace;
  line-height: 1.6;
  caret-color: black;
}

.editor-textarea::placeholder {
  color: #9ca3af;
}

.editor-container::-webkit-scrollbar {
  display: none;
}

.editor-container {
  -ms-overflow-style: none;
  scrollbar-width: none;
}
</style>