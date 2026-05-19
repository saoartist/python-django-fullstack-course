# Lesson 02: if/else, loop, list, dict, function (เริ่มแบบช้า ๆ)

## วันนี้จะได้อะไร

บทนี้จะต่อจากบทแรก เพื่อให้เขียนโปรแกรมที่ "คิดและตัดสินใจ" ได้

หัวข้อ:
- if/else (ถ้า...ไม่งั้น)
- loop (ทำซ้ำ)
- list (รายการข้อมูล)
- dict (ข้อมูลแบบคู่ คีย์:ค่า)
- function (ชุดคำสั่งที่เรียกใช้ซ้ำ)

## ตัวอย่างปัญหา

เราจะทำโปรแกรมเช็กคะแนนนักเรียน:
- รับคะแนน
- บอกว่า "ผ่าน" หรือ "ยังไม่ผ่าน"
- เก็บชื่อวิชาใน list
- เก็บข้อมูลนักเรียนใน dict

---

## โค้ดตัวอย่าง

สร้างไฟล์ `score_check.py`

```python
student_name = input("ชื่อนักเรียน: ")
score_text = input("คะแนน (0-100): ")
score = int(score_text)

if score >= 50:
    result = "ผ่าน"
else:
    result = "ยังไม่ผ่าน"

subjects = ["คณิต", "วิทย์", "อังกฤษ"]

student_profile = {
    "name": student_name,
    "score": score,
    "result": result
}

def show_profile(profile):
    print("----- Student Profile -----")
    print("ชื่อ:", profile["name"])
    print("คะแนน:", profile["score"])
    print("ผลการเรียน:", profile["result"])

print("วิชาที่ต้องเรียนวันนี้:")
for subject in subjects:
    print("-", subject)

show_profile(student_profile)
```

## อธิบายแบบง่าย

- `if score >= 50:`
: ถ้าคะแนนมากกว่าหรือเท่ากับ 50

- `else:`
: ถ้าไม่เข้าเงื่อนไขด้านบน ให้ทำอีกทาง

- `subjects = [...]`
: list คือกล่องที่เก็บข้อมูลหลายชิ้นเรียงกัน

- `student_profile = { ... }`
: dict คือการเก็บข้อมูลแบบป้ายชื่อ เช่น `name: มิน`

- `def show_profile(profile):`
: function คือชุดคำสั่งที่ตั้งชื่อไว้ แล้วเรียกใช้ซ้ำได้

- `for subject in subjects:`
: loop เพื่อทำซ้ำทีละตัวในรายการ

---

## Checkpoint

1. if กับ else ต่างกันยังไง?
2. list กับ dict ต่างกันยังไง?
3. ทำไมการแยกเป็น function ถึงทำให้โค้ดอ่านง่ายขึ้น?
