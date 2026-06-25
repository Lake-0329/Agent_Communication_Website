import { createRouter, createWebHistory } from "vue-router";
import Home from "../pages/Home.vue";
import AdminLogin from "../pages/AdminLogin.vue";
import AdminDashboard from "../pages/AdminDashboard.vue";
import UserManagement from "../pages/UserManagement.vue";
import ContentAudit from "../pages/ContentAudit.vue";
import CodeEditor from "../pages/CodeEditor.vue";

const routes = [
  { path: "/", component: Home, meta: { title: "Home" } },
  { path: "/admin-login", component: AdminLogin, meta: { title: "Admin Login" } },
  { path: "/admin", component: AdminDashboard, meta: { title: "Admin Dashboard" } },
  { path: "/admin/users", component: UserManagement, meta: { title: "User Management" } },
  { path: "/admin/audit", component: ContentAudit, meta: { title: "Content Audit" } },
  { path: "/admin/code", component: CodeEditor, meta: { title: "Code Editor" } }
];

const router = createRouter({
  history: createWebHistory(),
  routes,
});

export default router;
