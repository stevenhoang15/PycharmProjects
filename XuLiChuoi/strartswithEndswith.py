def TimSoVietel(sodau):
    soArr=["0978123456", '0912345784', '0982146785', '0812234567','0812896234', '0923455667','0812456783','0914567322','0812576921']
    for phone in soArr:
        if phone.startswith(sodau):
            return f"{phone} la so viettel"
        return "<emty>"
print("Chuong trinh tim so vietel:")
sodau = input("Nhap dau so:")
a=TimSoVietel(sodau)
print(a)
def DanhSachSoViettel(soDau):
    soArr = ['0978123456', '0912345784', '0982146785', '0812234567', '0812896234', '0923455667', '0812456783',
             '0914567322', '0812576921']
    dsSoArr = []
    for phone in soArr:
        if phone.startswith(soDau):
            dsSoArr.append(phone)
        return dsSoArr
    return"<emty>"
print("Chuong trinh tim danh sach so viettel !")
soDau=input("Nhap dau so:")
dsSo=DanhSachSoViettel(soDau)
print(dsSo)


