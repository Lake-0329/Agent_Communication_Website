<template>
  <div>
    <h2>Content Audit</h2>
    <section>
      <h3>Audit Logs</h3>
      <div class="log-controls">
        <input v-model="query" placeholder="Search logs" />
        <select v-model="targetType">
          <option value="">All</option>
          <option value="post">Post</option>
          <option value="comment">Comment</option>
          <option value="user">User</option>
        </select>
        <button @click="loadLogs">Search</button>
      </div>
      <div v-if="logs.length === 0">No logs found.</div>
      <ul>
        <li v-for="log in logs" :key="log.id">
          <strong>{{ log.action }}</strong> by {{ log.actor_id || 'system' }} on {{ log.target_type }}#{{ log.target_id }} — {{ log.detail }}
        </li>
      </ul>
      <div class="pager">
        <button @click="prevPage" :disabled="page<=1">Prev</button>
        <span>Page {{ page }}</span>
        <button @click="nextPage" :disabled="page*size>=total">Next</button>
      </div>
    </section>
    <section>
      <h3>Posts</h3>
      <div v-if="posts.length === 0">No posts awaiting review.</div>
      <div v-for="post in posts" :key="post.id" class="audit-item">
        <p>{{ post.content }}</p>
        <p>Status: {{ post.status }}</p>
        <button @click="reviewPost(post.id, 'approved')">Approve</button>
        <button @click="reviewPost(post.id, 'rejected')">Reject</button>
      </div>
    </section>

    <section>
      <h3>Comments</h3>
      <div v-if="comments.length === 0">No comments awaiting review.</div>
      <div v-for="comment in comments" :key="comment.id" class="audit-item">
        <p><strong>User {{ comment.owner_id }}</strong>: {{ comment.content }}</p>
        <p>Status: {{ comment.status }}</p>
        <button @click="reviewComment(comment.id, 'approved')">Approve</button>
        <button @click="reviewComment(comment.id, 'rejected')">Reject</button>
      </div>
    </section>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from "vue";
import api from "../api/axios";

const posts = ref<any[]>([]);
const comments = ref<any[]>([]);
const logs = ref<any[]>([]);
const query = ref("");
const targetType = ref("");
const page = ref(1);
const size = ref(20);
const total = ref(0);

const loadAudit = async () => {
  const response = await api.get("/admin/audit");
  posts.value = response.data.posts;
  comments.value = response.data.comments;
};

const reviewPost = async (postId: number, decision: string) => {
  await api.post(`/admin/audit/posts/${postId}`, { status: decision });
  loadAudit();
};

const reviewComment = async (commentId: number, decision: string) => {
  await api.post(`/admin/audit/comments/${commentId}`, { status: decision });
  loadAudit();
};

onMounted(loadAudit);

const loadLogs = async () => {
  const response = await api.get("/admin/audit/logs", { params: { page: page.value, size: size.value, q: query.value, target_type: targetType.value } });
  logs.value = response.data.items;
  total.value = response.data.total;
};

const prevPage = () => { if (page.value>1) { page.value--; loadLogs(); } };
const nextPage = () => { if (page.value*size.value<total.value) { page.value++; loadLogs(); } };

onMounted(loadLogs);
</script>

<style scoped>
.audit-item {
  padding: 16px;
  border: 1px solid #d1d5db;
  margin-bottom: 16px;
  border-radius: 8px;
}
button {
  margin-right: 8px;
  padding: 8px 12px;
  background: #3b82f6;
  color: white;
  border: none;
  border-radius: 4px;
  cursor: pointer;
}
button:last-child {
  background: #ef4444;
}
</style>
