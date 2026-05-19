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
