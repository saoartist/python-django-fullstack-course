balance = 0

while True:
    print("\n========== ATM SYSTEM ==========")
    print("1. ฝากเงิน")
    print("2. ถอนเงิน")
    print("3. ดูยอดเงิน")
    print("4. ออก")

    choice = input("\nเลือก (1-4): ")

    if choice == "1":
        amount = int(input("ฝากเงินจำนวน: "))
        if amount > 0:
            balance += amount
            print(f"ฝากเงินสำเร็จ! ยอดเงินปัจจุบัน: {balance}")
        else:
            print("จำนวนเงินต้องมากกว่า 0")

    elif choice == "2":
        amount = int(input("ถอนเงินจำนวน: "))
        if amount <= 0:
            print("จำนวนเงินต้องมากกว่า 0")
        elif amount > balance:
            print(f"เงินไม่พอ! ยอดเงินปัจจุบัน: {balance}")
        else:
            balance -= amount
            print(f"ถอนเงินสำเร็จ! ยอดเงินปัจจุบัน: {balance}")

    elif choice == "3":
        print(f"ยอดเงินปัจจุบัน: {balance}")

    elif choice == "4":
        print("ขอบคุณที่ใช้บริการ!")
        break

    else:
        print("เลือกไม่ถูก กรุณาเลือก 1-4")
