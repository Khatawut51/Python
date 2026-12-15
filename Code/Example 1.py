print ("เริ่มโปรแกรม") # print = แสดงผล
print ("คำรวณรายรับรายจ่าย")
print ("จบ")

income = 1500 # income เก็บยอดเงินรายได้
expense = 700 # expense เก็บยอดเงินรายจ่าย
balance = income - expense # คำนวณหายอดคงเหลือ
print ("ยอดคงเหลือ : ",balance)

quantity = 3 # ตัวเลขจำนวนเต็ม int 
price = 35.50  # ตัวเลขจำนวนจริง float
store = "BPG" # อักขระ str 
#Boolean เท็จและจริง
# เครื่องหมายในการคำนวณ + - * /

total1 = 100 + 20 / 2*4
total2 = (100+20) * 2
print (total1)
print (total2)

income = input("รายรับ : ")
i = income + income
print (income)
print (type(income))

income = float(input("รายรับ : ")) # input รับค่าจากผู้ใช้ถ้าไม่กำหนด i
i = income / 7
print("ยอดคงเหลือ :",i,"บาท")
print(f"ยอดคงเหลือ : {i} บาท")

income = float(input("รายรับ : "))
i = income / 7
print("ยอดคงเหลือ :",i,"บาท")
print(f"ยอดคงเหลือ : {i:,.2f} บาท") # f-string (f"ข้อความ(ตัวแปร)ข้อความ) ใช้แสดงผล และกำหนด
