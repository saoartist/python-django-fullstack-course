# Lesson 03: CRUD API

## Overview
วันนี้จะเรียนอะไร
- สร้าง API ให้ทา Create Read Update Delete ได้ครบ

ทาไปเพื่ออะไร
- TODO app จริงต้องเพิ่มงาน ดูงาน แก้งาน และลบงานได้

สุดท้ายจะทาอะไรได้
- มี endpoint สาหรับรายการทั้งหมดและรายการรายตัว

## Step-by-step
1. สร้าง serializer ของ Todo
2. สร้าง view สองตัว
3. ผูก URL สองเส้น

## โค้ด URL
```python
from django.urls import path
from .views import TodoListCreateAPIView, TodoDetailAPIView

urlpatterns = [
	path("todos/", TodoListCreateAPIView.as_view(), name="todo-list-create"),
	path("todos/<int:pk>/", TodoDetailAPIView.as_view(), name="todo-detail"),
]
```

อธิบายโค้ดทีละบรรทัด
- บรรทัด 1 import path เพื่อกาหนดเส้นทาง URL
- บรรทัด 2 import view ที่ใช้กับรายการทั้งหมดและรายตัว
- บรรทัด 5 route todos/ ใช้กับ GET และ POST
- บรรทัด 6 route todos/<int:pk>/ ใช้กับ GET PUT DELETE รายตัว

ถ้าไม่แยก list กับ detail
- โค้ด view จะซับซ้อนและดูแลยากเมื่อระบบโตขึ้น

## Checkpoint
ลองบอกว่าแต่ละ method ควรยิงไปที่ URL ไหน
- GET ทั้งหมด
- POST เพิ่มงาน
- PUT แก้งาน id=3
- DELETE ลบงาน id=3

## Error ที่พบบ่อย
1. 405 Method Not Allowed
- สาเหตุ: ยิง method ผิด endpoint
- วิธีแก้: เช็ก mapping ของ URL และ view

2. 404 Not Found
- สาเหตุ: id ไม่ถูกต้องหรือไม่มีในฐานข้อมูล
- วิธีแก้: เช็กข้อมูลจริงก่อนยิง PUT/DELETE
