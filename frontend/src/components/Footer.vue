<template>
  <footer class="footer">
    <p class="footer-text">2025 html-trainer</p>
  </footer>
</template>

<script>
import { defineComponent } from 'vue';

export default defineComponent({
  name: 'Footer',
});
</script>

<style scoped>
.footer {
  padding: 20px 40px;
  text-align: center;
  border-top: 1px solid #e5e7eb;
  background-color: #ffffff;
}

.footer-text {
  font-size: 14px;
  color: #6b7280;
}
</style>