<template>
  <div>
    <h2>Admin Dashboard</h2>
    <p>Welcome to the admin management console. Use the sidebar or navigation links to review content and manage users.</p>
    <div class="card-row">
      <div class="card">
        <h3>Users</h3>
        <router-link to="/admin/users">Manage Users</router-link>
      </div>
      <div class="card">
        <h3>Content Audit</h3>
        <router-link to="/admin/audit">Review Posts & Comments</router-link>
      </div>
      <div class="card">
        <h3>Code Editor</h3>
        <router-link to="/admin/code">Edit Content Templates</router-link>
      </div>
    </div>
  </div>
</template>

<style scoped>
.card-row {
  display: grid;
  grid-template-columns: repeat(3, minmax(200px, 1fr));
  gap: 16px;
  margin-top: 24px;
}
.card {
  padding: 20px;
  border: 1px solid #e5e7eb;
  border-radius: 8px;
}
</style>
