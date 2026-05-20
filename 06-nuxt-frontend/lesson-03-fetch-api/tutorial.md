# Lesson 03: Fetch API

## Overview
วันนี้จะเรียนอะไร
- ดึงข้อมูลจาก backend API
- แสดงผลรายการ TODO บนหน้าเว็บ

## โค้ดตัวอย่าง
```vue
<script setup>
const { data: todos } = await useFetch('http://localhost:8000/api/todos/')
</script>
```

อธิบาย
- useFetch ส่ง request ไป backend
- ข้อมูลที่ได้เก็บในตัวแปร todos

## Checkpoint
ถ้า API server ปิดอยู่ หน้าเว็บควรแสดงข้อความอะไร

## Error ที่พบบ่อย
- CORS error
- URL endpoint ผิด
