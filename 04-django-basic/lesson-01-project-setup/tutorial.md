# Lesson 01: Django Project Setup

## Overview
วันนี้จะเรียนอะไร
- สร้างโปรเจกต์ Django ครั้งแรก
- เข้าใจไฟล์หลักที่ต้องรู้

ทาไปเพื่ออะไร
- เพื่อมี backend project ที่เริ่มรันได้จริง

สุดท้ายจะทาอะไรได้
- รันเซิร์ฟเวอร์ Django และเข้าใจไฟล์ settings.py urls.py

## Step-by-step
1. สร้าง virtual environment
2. ติดตั้ง django
3. รันคำสั่ง startproject
4. รันเซิร์ฟเวอร์

## คำสั่ง
```bash
python -m venv .venv
pip install django
django-admin startproject school_site .
python manage.py runserver
```

อธิบาย
- venv แยกแพ็กเกจของโปรเจกต์
- startproject สร้างโครงสร้าง django
- runserver ใช้ทดสอบในเครื่อง

## Checkpoint
ลองอธิบายว่าเหตุใดต้องใช้ virtual environment

## Error ที่พบบ่อย
- command not found เพราะยังไม่ได้ activate venv
- port ชนเพราะมีเซิร์ฟเวอร์รันอยู่
