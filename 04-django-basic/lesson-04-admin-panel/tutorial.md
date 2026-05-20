# Lesson 04: Django Admin Panel

## Overview
วันนี้จะเรียนอะไร
- เปิดใช้งาน Django Admin
- ลงทะเบียน model ให้จัดการผ่านหน้า admin ได้

## โค้ดตัวอย่าง
```python
from django.contrib import admin
from .models import Post

admin.site.register(Post)
```

อธิบาย
- import admin เพื่อใช้งานระบบหลังบ้าน
- import Post เพื่อบอกว่าเราจะจัดการข้อมูลนี้
- register เพื่อให้ Post ไปโผล่ในหน้า admin

## Checkpoint
ถ้าหน้า admin เข้าไม่ได้ ให้เช็กอะไรบ้าง

## Error ที่พบบ่อย
- ยังไม่ได้สร้าง superuser
- URL admin ยังไม่ถูกเปิด
