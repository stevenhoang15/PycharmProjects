from math import *
def hay(f,x):
    return f(x)
binhphuong=hay(lambda x:x**2,5)
print(binhphuong)
def CanBac2(x):
    return sqrt(x)
canbachai=hay(lambda x:sqrt(x),9)
print(canbachai)

def ham(f,x,y):
    return f(x,y)
print(ham(lambda x,y:x/y,9,8))
print(ham(lambda x,y:x**y,5,4))
def ChiaHet(x,y):
    return x%y==0
a=ham(ChiaHet,8,6)
print(a)
def hieu(x,y):
    return x-y
c=ham(lambda x,y:x-y,8,5)
print(c)
d=ham(hieu,9,4)
print(d)
def hocham(f,a):
    return f(a)
def SoNguyenTo(a):
    dem=0
    for i in range(1,a+1):
        if a%i is 0:
            dem+=1
    return dem==2 and f"{a} la so nguyen to"
h=hocham(SoNguyenTo,5)
print(h)

