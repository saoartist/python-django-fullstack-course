# Lesson 02: APIView และ ViewSet

## Overview
วันนี้จะเรียนอะไร
- ความต่างระหว่าง APIView และ ViewSet

## สรุปแบบง่าย
- APIView เหมาะกับงานที่ต้องควบคุมละเอียด
- ViewSet เหมาะกับ CRUD มาตรฐานที่ต้องทาเร็ว

## ตัวอย่าง APIView
```python
class TodoListAPIView(APIView):
    def get(self, request):
        ...
```

## ตัวอย่าง ViewSet
```python
class TodoViewSet(ModelViewSet):
    queryset = Todo.objects.all()
    serializer_class = TodoSerializer
```

## Checkpoint
โปรเจกต์ TODO ทั่วไปควรเริ่มด้วย APIView หรือ ViewSet เพราะอะไร

## Error ที่พบบ่อย
- ลืมผูก router กับ ViewSet
- ลืมกาหนด serializer_class
