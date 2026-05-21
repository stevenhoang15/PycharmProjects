d1=1.11-1.10
d2=2.11-2.10
print(f"d1={d1}")
print(f"d2={d2}")
diff=d1-d2
if diff<0:
    diff=-diff
elif diff<0.000001:
    print("Giống nhau !")
else:
    print("Khác")
print("Giống nhau:")if diff<0.000001 else ("Khác nhau")