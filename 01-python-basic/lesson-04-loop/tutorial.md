# Lesson 04: Loop (ลูป)

## วันนี้จะเรียนอะไร
- การวนซ้ำด้วย for
- การวนซ้ำด้วย while
- Break และ continue

## ทำไปเพื่ออะไร
- ถ้าต้องพิมพ์ 1-100 ไม่ต้องพิมพ์ 100 ครั้ง
- Loop = วนซ้ำ

---

## 🎓 บทเรียน

### For Loop
```python
for i in range(5):
    print(i)
```

**ผลลัพธ์:**
```
0
1
2
3
4
```

### For Loop ที่เข้าใจง่ายกว่า
```python
for i in range(1, 6):  # วนจาก 1 ถึง 5
    print(i)
```

**ผลลัพธ์:**
```
1
2
3
4
5
```

### While Loop
```python
count = 0
while count < 5:
    print(count)
    count = count + 1
```

**ผลลัพธ์:**
```
0
1
2
3
4
```

### Break (ออกจาก Loop)
```python
for i in range(10):
    if i == 5:
        break
    print(i)
```

**ผลลัพธ์:**
```
0
1
2
3
4
```

### Continue (ข้ามการทำซ้ำนี้)
```python
for i in range(5):
    if i == 2:
        continue
    print(i)
```

**ผลลัพธ์:**
```
0
1
3
4
```

### Checkpoint
- ✓ สำหรับ vs while ต่างกันยังไง
- ✓ range(5) ผลลัพธ์อะไร
- ✓ break ใช้ทำอะไร
- ✓ continue ใช้ทำอะไร