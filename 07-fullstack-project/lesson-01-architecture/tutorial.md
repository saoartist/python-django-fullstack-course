# Lesson 01: Fullstack Architecture

## Overview
วันนี้จะเรียนอะไร
- ออกแบบโครงสร้างโปรเจกต์ fullstack
- แยกงาน frontend backend database

ทาไปเพื่ออะไร
- เพื่อป้องกันการเริ่มโปรเจกต์แบบมั่วและแก้ยาก

สุดท้ายจะทาอะไรได้
- วาด architecture ของโปรเจกต์ Todo แบบเต็มระบบ

## ตัวอย่างโครงสร้าง
```text
frontend/ (Nuxt)
backend/ (Django DRF)
database/ (SQLite หรือ PostgreSQL)
```

## Checkpoint
ลองอธิบายว่าข้อมูลจากฟอร์มเพิ่มงานจะผ่านส่วนใดบ้างก่อนถูกบันทึก

## Error ที่พบบ่อย
- แยกโฟลเดอร์ไม่ชัด ทาให้ deploy ยาก
- ตั้งชื่อ endpoint ไม่สอดคล้องกับ frontend
