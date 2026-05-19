# Completed Code: ATM System

balance = 0

while True:
    print("\n========== ATM SYSTEM ==========")
    print("1. ฝากเงิน")
    print("2. ถอนเงิน")
    print("3. ดูยอดเงิน")
    print("4. ออก")
    
    choice = input("\nเลือก (1-4): ")
    
    if choice == "1":
        # ฝากเงิน
        amount = int(input("ฝากเงินจำนวน: "))
        if amount > 0:
            balance = balance + amount
            print(f"ฝากเงินสำเร็จ! ยอดเงินปัจจุบัน: {balance}")
        else:
            print("จำนวนเงินต้องมากกว่า 0")
    
    elif choice == "2":
        # ถอนเงิน
        amount = int(input("ถอนเงินจำนวน: "))
        if amount > balance:
            print(f"เงินไม่พอ! ยอดเงินปัจจุบัน: {balance}")
        elif amount > 0:
            balance = balance - amount
            print(f"ถอนเงินสำเร็จ! ยอดเงินปัจจุบัน: {balance}")
        else:
            print("จำนวนเงินต้องมากกว่า 0")
    
    elif choice == "3":
        # ดูยอดเงิน
        print(f"ยอดเงินปัจจุบัน: {balance}")
    
    elif choice == "4":
        # ออก
        print("ขอบคุณที่ใช้บริการ!")
        break
    
    else:
        print("เลือกไม่ถูก กรุณาเลือก 1-4")
