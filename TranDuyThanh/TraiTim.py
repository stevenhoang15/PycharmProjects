x=int(input("Nhập X:"))
n=int(input("Nhập N:"))
iTong=0
for i in range(1,n+1):
    iTu=x**i
    iMau=1
    for a in range(1,n+1):
        iMau*=a
    iTong=iTong+(iTu/iMau)
print(f"Tổng là:{iTong}")

