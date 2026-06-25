<template>
  <div class="admin-login">
    <h2>Admin Login</h2>
    <form @submit.prevent="login">
      <div>
        <label>Username</label>
        <input v-model="form.username" placeholder="admin" />
      </div>
      <div>
        <label>Password</label>
        <input type="password" v-model="form.password" placeholder="password" />
      </div>
      <button type="submit">Login</button>
    </form>
    <p v-if="error" class="error">{{ error }}</p>
  </div>
</template>

<script setup lang="ts">
import { ref } from "vue";
import { useRouter } from "vue-router";
import api from "../api/axios";
import { useUserStore } from "../stores/user";

const router = useRouter();
const store = useUserStore();
const form = ref({ username: "admin", password: "admin123" });
const error = ref("");

const login = async () => {
  try {
    const response = await api.post("/auth/login", form.value);
    store.setToken(response.data.access_token);
    store.setAdmin(true);
    router.push("/admin");
  } catch (err) {
    error.value = "Login failed. Check credentials.";
  }
};
</script>

<style scoped>
.admin-login {
  max-width: 420px;
  margin: 0 auto;
}
.error {
  color: #ef4444;
}
</style>
