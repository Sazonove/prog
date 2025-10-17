<script setup>
import Header from './components/Header.vue';
import Footer from './components/Footer.vue';
</script>

<template>
  <div class="app-wrapper">
    <Header />
    <div class="layout-container">
      <router-view></router-view>
    </div>
    <Footer />
  </div>
</template>

<style scoped>
.app-wrapper {
  position: relative;
  display: flex;
  flex-direction: column;
  min-height: 100vh;
  width: 100%;
  overflow-x: hidden;
}

.layout-container {
  flex-grow: 1;
  display: flex;
  flex-direction: column;
  height: 100%;
}
</style>