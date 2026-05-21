def fibonacci(n):
    if n<=2:
        return 1
    return fibonacci(n-1)+fibonacci(n-2)
n=int(input("Nhập n:"))
print(fibonacci(n))
def listfibonacci(n):
    for i in range(1,n+1):
        print(fibonacci(i),end="\t")
print(listfibonacci(n))
