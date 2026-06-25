<template>
  <div>
    <h2>Code Editor</h2>
    <p>This placeholder page is for site code or content template management.</p>
    <textarea v-model="code" rows="16" cols="80"></textarea>
    <div>
      <button @click="save">Save</button>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref } from "vue";

const code = ref("// Add your editable site template or settings here.");
const save = () => {
  alert("Code save is not implemented yet.");
};
</script>

<style scoped>
textarea {
  width: 100%;
  margin-top: 16px;
  padding: 12px;
  border-radius: 8px;
  border: 1px solid #d1d5db;
  font-family: monospace;
}
button {
  margin-top: 12px;
  padding: 10px 16px;
  background: #10b981;
  color: white;
  border: none;
  border-radius: 4px;
}
</style>
