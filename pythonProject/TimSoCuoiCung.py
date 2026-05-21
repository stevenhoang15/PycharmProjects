from random import *
lst=[1,2,3,4,5,6,7,8,9,10]
"""lst1 = lst[0:5:1]
print(lst1)
print(lst.pop(3))
print(lst)
print(lst[::3])
lst3 = lst[-2:]
print(lst3)
#print(lst[-3::1])
print(lst)
a= lst[-2:-9:-1]
print(a)
b= lst[2:9:1]
print(b)"""
n=9
for i in range(9):
    a=randint(0,n)
    b=randint(0,n)
    lsta = lst[a] + lst[b] + 1
    print(lsta)
    lst.pop(a)
    lst.pop(b)
    lst.append(lsta)
    n=n-1
print(lst)