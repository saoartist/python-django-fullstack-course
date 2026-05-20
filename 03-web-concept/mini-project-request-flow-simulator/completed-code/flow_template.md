# Flow Example

ผู้ใช้ -> Frontend -> POST /api/todos -> Backend -> Database -> Backend -> Frontend

| Action | Method | Endpoint | Result |
| --- | --- | --- | --- |
| เพิ่มงาน | POST | /api/todos | สร้างงานใหม่ |
| ดูรายการงาน | GET | /api/todos | ได้ลิสต์งาน |
| แก้งาน | PUT | /api/todos/1 | ข้อมูลอัปเดต |
| ลบงาน | DELETE | /api/todos/1 | ลบข้อมูลสาเร็จ |
