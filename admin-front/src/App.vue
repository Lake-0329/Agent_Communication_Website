<template>
  <div class="app-shell">
    <header>
      <h1>{{ title }}</h1>
      <nav>
        <router-link to="/">Home</router-link>
        <router-link to="/admin-login">Admin Login</router-link>
        <router-link to="/admin">Admin</router-link>
      </nav>
    </header>
    <main>
      <router-view />
    </main>
  </div>
</template>

<script setup lang="ts">
import { computed } from "vue";
import { useRoute } from "vue-router";

const route = useRoute();
const title = computed(() => route.meta.title || "Admin Panel");
</script>

<style scoped>
.app-shell {
  max-width: 1080px;
  margin: 0 auto;
  padding: 24px;
}
header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 24px;
}
nav a {
  margin-right: 16px;
  text-decoration: none;
  color: #3b82f6;
}
nav a.router-link-active {
  font-weight: 700;
}
main {
  min-height: 72vh;
}
</style>
