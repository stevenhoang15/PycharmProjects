#pdeucode bubblesort
lst=[1,-1,-3,5,-4,9,-12,10,2]
for i in range(len(lst)):
    for a in range(0,len(lst)-1):
        for n in range(a,a+1):
            if lst[n]>lst[n+1]:
                lst[n],lst[n+1]=lst[n+1],lst[n]

print(lst)




















