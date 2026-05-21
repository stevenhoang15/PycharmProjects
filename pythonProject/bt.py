import time
h=time.strftime("%d/%m/%y,%H:%M:%S")
f=time.localtime()
g=f.tm_year

print("Bảo dưỡng xế hộp")

a=float(input("Bạn có muốn thanh toán khoản vay:"))
b=float(input("Hãy nhập tiền bảo hiểm xe bạn:"))
c=float(input("Nhập tiền xăng cho xe của bạn:"))
d=float(input("Nhập tiền dầu cho xe của bạn:"))
e=float(input("Nhập tiền bảo dưỡng xe bạn:"))
tong=a+b+c+d+e
print(f"Tổng chi phí hàng tháng cho xe của bạn là {tong}")
if g%400==0:
    tongnam=tong*366
    print(f"Không có vấn đề gì phát sinh thì tổng chi phí một năm cho xe của bạn là:{tongnam}")
else:
    tongnam=tong*365
    print(f"Không có vấn đề gì phát sinh thì tổng chi phí một năm cho xe của bạn là:{tongnam}")

