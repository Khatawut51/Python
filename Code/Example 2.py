#22 ธันวาคม 2569
qty = "12"
unit_price = 2.5
num1 = 1250
num2 = 500
print (num1/num2)# /หารปกติ
print (num1//num2)# /หารปัดเศษลง
print (num1%num2)# %หารเอาเศษ

pages = 1255
per_ream = 480
print(f"{(pages / per_ream):.2f}")
print(pages // per_ream)
print(pages % per_ream)

##customer = input ("ชื่อลูกค้า : ")
##pages_count = int(input("จำนวนกระดาษ : "))
##price = float(input("ราคา : "))

bw_rate = 1.50
color_rate = 8.00
binding_rate = 35.00
bw_qty = int(input("จำนวนหน้าขาวดำ :"))
color_qty = int(input("จำนวนหน้าสี : "))
binding_qty = int(input("จำนวนที่เข้าเล่ม : ")) 
print (f"ขาวดำแผ่นละ : {bw_rate:.2f}")
print (f"สีแผ่นละ : {color_rate:.2f}")
print (f"เข้าเล่ม เล่มละ : {binding_rate:.2f}")

#คำนวณ
bw_cost = bw_rate * bw_qty
color_cost = color_rate * color_qty
binding_cost = binding_rate * binding_qty
total = bw_cost + color_cost + binding_cost

print (f"ราคาหน้าขาวดำทั้งหมดที่ต้องจ่าย : {bw_cost}")
print (f"ราคาหน้าสีทั้งหมดที่ต้องจ่าย : {color_cost}")
print (f"ราคาเข้าเล่มทั้งหมดที่ต้องจ่าย : {binding_cost}")
print (f"ราคาทั้งหมดที่ต้องจ่าย : {bw_cost} บาท")
