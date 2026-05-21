
def UCLN(a,b):
    """Hàm này dùng để tìm UCLN của hai số
    Ví dụ:a=6,b=8 UCLN của a, b là:2"""
    min=a if a<b else b
    for i in range(min,0,-1):
        if a%i==0 and b%i==0:
            return i
    return 1

