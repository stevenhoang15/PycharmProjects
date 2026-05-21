c='C:/user/music/mp3'
if c.endswith('mp3'):
    print("Bài nhac kiểu mp3")
if c.startswith('C:'):
    print("Bài nhạc ở trong ổ C")
def LocSoDienThoai(dauso):
    lstArr=['0986305775','0912397812','0734436981','0526735874','0978256689','0563824675']
    for phone in lstArr:
        if phone.startswith(dauso):
            return phone
    return "<empty>"
dauso=input("Nhập 2 số đầu của bạn:")
print(LocSoDienThoai(dauso))
def LocToanBoDauSo(dauso):
    lstArr=['0986305775','0912397812','0734436981','0526735874','0978256689','0563824675']
    phoneFound=[]
    for phone in lstArr:
        if phone.startswith(dauso):
            phoneFound.append(phone)
    print (phoneFound)
dauso=input("Nhập 2 số đầu trong số của bạn:")
print(LocToanBoDauSo(dauso))
