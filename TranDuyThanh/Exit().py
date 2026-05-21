##hàm thoát khỏi phần mềm
print("Chương trình kiểm tra số nguyên tố:")
while True:
    n=int(input("Nhập một số :"))
    dem=0
    for i in range(1,n+1):
        if n%i==0:
            dem+=1
    if dem==2:
        print(f"{n} là số nguyên tố")
    else:
        print(f"{n} không là số nguyên tố")
    print("Có muốn nhập tiếp hay không:(c/k)")
    if input()=="k":
        exit()



