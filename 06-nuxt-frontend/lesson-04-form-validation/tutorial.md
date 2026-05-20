# Lesson 04: Form Validation

## Overview
วันนี้จะเรียนอะไร
- รับข้อมูลจากฟอร์ม
- ตรวจสอบข้อมูลก่อนส่ง API

## โค้ดตัวอย่าง
```vue
if (!title.value.trim()) {
  error.value = 'กรุณากรอกชื่องาน'
  return
}
```

อธิบาย
- trim ป้องกันค่าว่างที่เป็นช่องว่างล้วน
- ถ้าข้อมูลไม่ผ่านให้หยุดก่อนส่ง API

## Checkpoint
validation ฝั่ง frontend กับ backend ต้องมีทั้งคู่หรือไม่ เพราะอะไร

## Error ที่พบบ่อย
- ลืม reset error หลังกรอกถูก
- ส่งข้อมูลว่างจน backend ตอบ 400
