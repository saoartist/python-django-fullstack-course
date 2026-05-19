# Lesson 02: Model, Migration, Admin

## วันนี้จะทำ
- สร้าง model สำหรับ TODO
- migrate เข้า database
- ลงทะเบียน model ใน admin

## ตัวอย่าง model
```python
from django.db import models

class Todo(models.Model):
    title = models.CharField(max_length=120)
    is_done = models.BooleanField(default=False)

    def __str__(self):
        return self.title
```

## คำสั่ง migration
```bash
python manage.py makemigrations
python manage.py migrate
```

## Checkpoint
1. migration คืออะไร
2. ถ้าไม่ migrate จะเกิดอะไร
3. ทำไมต้องมี __str__
