a= int(input("Nhap diem toan: "))
b= int(input("Nhap diem anh: "))
c= int(input("Nhap diem van: "))
dtb= float((a+b+c)/3)
print("Điểm trung bình = {:.2f}".format(dtb))
if dtb>=   8:
    print('Ban dat hoc sinh gioi')
elif dtb<8 and dtb>=5:
    print('Ban dat hoc sinh kha')
else :
    print('Ban dat hoc sinh trung binh')