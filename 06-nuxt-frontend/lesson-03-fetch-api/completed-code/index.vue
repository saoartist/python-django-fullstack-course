<template>
  <div>
    <h1>รายการ TODO</h1>
    <ul>
      <li v-for="todo in todos" :key="todo.id">{{ todo.title }}</li>
    </ul>
  </div>
</template>

<script setup>
const { data: todos } = await useFetch('http://localhost:8000/api/todos/')
</script>
