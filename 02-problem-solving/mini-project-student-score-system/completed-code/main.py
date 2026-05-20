name = input("ชื่อนักเรียน: ")
s1 = int(input("คะแนนวิชา 1: "))
s2 = int(input("คะแนนวิชา 2: "))
s3 = int(input("คะแนนวิชา 3: "))

average = (s1 + s2 + s3) / 3
print("ค่าเฉลี่ย:", average)

if average >= 50:
    print(name, "ผ่าน")
else:
    print(name, "ไม่ผ่าน")
