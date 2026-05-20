# Lesson 01: Serializer

## Overview
วันนี้จะเรียนอะไร
- Serializer คืออะไร
- แปลงข้อมูล model เป็น JSON และรับ JSON เข้า model

## โค้ดตัวอย่าง
```python
from rest_framework import serializers
from .models import Todo

class TodoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Todo
        fields = ["id", "title", "done"]
```

อธิบาย
- TodoSerializer เป็นตัวกลางแปลงข้อมูล
- fields ระบุข้อมูลที่อนุญาตให้ส่งออกและรับเข้า

## Checkpoint
ถ้าลืมใส่ field title จะเกิดอะไรกับ API

## Error ที่พบบ่อย
- field name ไม่ตรง model
- ลืม import serializers
