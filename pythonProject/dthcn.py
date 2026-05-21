print("So sánh hình chữ nhật")
a1=float(input("Nhập chiều dài hình chữ nhật thứ nhất:"))
b1=float(input("Nhập chiều rộng hình chữ nhật thứ nhất:"))
dt1=a1*b1
a=float(input("Nhập chiều dài hình chữ nhật thứ 2:"))
b=float(input("Nhập chiều rộng hình chữ nhật thứ 2:"))
dt=a*b
if dt1>dt:
    print("HCN thứ nhất có diện tích lớn hơn HCN thứ 2")
if dt1<dt:
    print("HCN thứ 2 có diện tích lớn hơn HCN thứ nhất")
else:
    print("2 HCN có diện tích bằng nhau")

