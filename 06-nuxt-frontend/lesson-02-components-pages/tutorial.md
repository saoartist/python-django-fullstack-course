# Lesson 02: Components และ Pages

## Overview
วันนี้จะเรียนอะไร
- แยกหน้าจอเป็นชิ้นเล็กด้วย components
- สร้างหลายหน้าใน pages

## ตัวอย่าง
```vue
<template>
  <TodoItem :title="item.title" />
</template>
```

อธิบาย
- TodoItem คือ component ย่อยที่ใช้ซ้าได้
- ส่งข้อมูลด้วย props เพื่อลดโค้ดซ้า

## Checkpoint
component ต่างจาก page อย่างไร

## Error ที่พบบ่อย
- ชื่อไฟล์ component ไม่ตรงตอน import
- ลืมส่ง props ที่จาเป็น
