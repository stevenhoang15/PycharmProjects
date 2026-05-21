from random import *
while True:
    a=randrange(1,101)
    dem=0
    while dem<7:
        b=int(input("Nhập số bạn chọn:"))
        if b>a:
            print("Số bạn chọn lớn hơn số máy")
        elif b<a:
            print("Số bạn chọn nhỏ hơn số máy")
