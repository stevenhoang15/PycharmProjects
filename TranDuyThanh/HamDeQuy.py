def factorial(n):
    if n==0:
        return 1
    else:
        return n*factorial(n-1)
n=int(input("Nhập n:"))
print(factorial(n))
print("*"*8)
a=int(input("Nhập a:"))
tich=1
for i in range(a,1,-1):
    tich*=i
print(tich)

