# Lesson 02: URL และ View

## Overview
วันนี้จะเรียนอะไร
- URL route คืออะไร
- View function รับ request และส่ง response อย่างไร

## ตัวอย่างโค้ด
```python
from django.http import HttpResponse

def home(request):
    return HttpResponse("Hello Django")
```

อธิบายทีละบรรทัด
- import HttpResponse เพื่อส่งข้อความกลับเบราว์เซอร์
- home(request) คือฟังก์ชันที่รับคาขอ
- return HttpResponse ส่งคาตอบกลับ

## Checkpoint
ถ้าต้องการหน้า /about ต้องเพิ่มที่ไฟล์ไหนบ้าง

## Error ที่พบบ่อย
- 404 เพราะยังไม่ได้เพิ่ม path ใน urls.py
- import ผิดไฟล์ view
