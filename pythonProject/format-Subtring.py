iArray=[]
for i in range(2000,3200+1,1):
    if (i%7==0 and i%5!=0):
        iArray.append(str(i))
print(';'.join(iArray))
iCounter=0
for j in iArray:
    iCounter+=1
print(iCounter)