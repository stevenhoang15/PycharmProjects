lst=[-2,3,5,8,-1,1,12,-9]
n=0
for a in range(n,len(lst)):
    for b in range(n+1,n+2):
        if lst[b]>lst[a]:
            lst[a],lst[b]=lst[b],lst[a]
print(lst)