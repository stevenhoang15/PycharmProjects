while True:
    n=int(input("Nhập số cần kiểm tra:"))
    dem=0
    for i in range(1,n+1):
        if n%i==0:
            dem+=1
    if dem<=2:
        print(n,"là số nguyên tố")
    else:
        print(n,"không là số nguyên tố")
    hoi=input("Bạn có muốn tiếp tục không:(có hoặc không)")
    if hoi=="không":
        print("Chào bạn")
        break
