#code selection sort
lst=[-11,2,9,4,8,7,5,3,-99,100]
n=0
while n<=len(lst)-1:
    for a in range(n,len(lst)):
        for b in range(a+1,len(lst)):
            if lst[b]>lst[a]:
                lst[a],lst[b]=lst[b],lst[a]
    n+=1
print(lst)
a,b=5,6
print(f'so={a}')


