<script setup>
const title = ref('')
const error = ref('')

function submitTodo() {
  if (!title.value.trim()) {
    error.value = 'กรุณากรอกชื่องาน'
    return
  }
  error.value = ''
  // ส่ง API ต่อ
}
</script>
