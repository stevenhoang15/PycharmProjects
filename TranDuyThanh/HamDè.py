x=int(input("Nhập x:"))
y=int(input("Nhập y:"))
def cong(x,y):
    return x+y
print(cong(x,y))
def PTB1(a,b):
    if a==0 and b==0:
        return "Vô số nghiệm"
    elif a==0 and b!=0:
        return "Vô nghiệm"
    else:
        return "Phương trình có nghiệm x={}".format(round(-b/a,2))
def XuatDuLieu(data):
    print(data)
XuatDuLieu("Xin chào")