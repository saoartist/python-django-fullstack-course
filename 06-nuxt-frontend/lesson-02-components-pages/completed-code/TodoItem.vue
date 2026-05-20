<template>
  <li :style="{ color: done ? 'green' : 'black' }">
    {{ title }}
  </li>
</template>

<script setup>
defineProps({
  title: { type: String, required: true },
  done: { type: Boolean, default: false }
})
</script>
