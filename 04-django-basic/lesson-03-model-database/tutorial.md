# Lesson 03: Model และ Database

## Overview
วันนี้จะเรียนอะไร
- สร้าง model เก็บข้อมูลบทความ
- migration คืออะไร

## โค้ดตัวอย่าง
```python
from django.db import models

class Post(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
```

อธิบาย
- Post คือโครงสร้างข้อมูลบทความ
- title เก็บหัวข้อ
- content เก็บเนื้อหา
- created_at เก็บเวลาสร้างอัตโนมัติ

ถ้าไม่สร้าง migration
- ตารางจริงจะไม่ถูกสร้างในฐานข้อมูล

## Checkpoint
หลังแก้ model ต้องรันคาสั่งอะไร 2 คาสั่ง

## Error ที่พบบ่อย
- ลืมเพิ่ม app ใน INSTALLED_APPS
- ลืม makemigrations และ migrate
