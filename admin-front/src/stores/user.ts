import { defineStore } from "pinia";

export const useUserStore = defineStore("user", {
  state: () => ({
    token: localStorage.getItem("access_token") || "",
    username: "",
    email: "",
    isAdmin: false,
  }),
  actions: {
    setToken(token: string) {
      this.token = token;
      localStorage.setItem("access_token", token);
    },
    setAdmin(value: boolean) {
      this.isAdmin = value;
    },
    clearToken() {
      this.token = "";
      localStorage.removeItem("access_token");
      this.isAdmin = false;
    },
  },
});
