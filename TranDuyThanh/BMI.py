def BMI(fCanNang,fChieuCao):
    return fCanNang/(fChieuCao**2)
def PhanLoaiBMI(bmi):
    if bmi<18.5:
        return "Gầy"
    elif 18.5<=bmi<=24.9:
        return "Cân đối"
    elif 25<=bmi<=29.9:
        return "Hơi béo"
    elif 30<=bmi<=34.9:
        return "Béo phì cấp độ 1"
    elif 35<=bmi<=39.9:
        return "Béo phì cấp độ 2"
    elif bmi>=40:
        return "Béo phì cấp độ 3"
fCanNang=float(input("Nhập cân nặng:"))
fChieuCao=float(input("Nhập chiều cao:"))
bmi=BMI(fCanNang,fChieuCao)
print(PhanLoaiBMI(bmi))
def NguyCoBenh(bmi):
    if bmi<18.5:
        return "Có khả năng thấp"
    elif 18.5<=bmi<=24.9:
        return "It nguy cơ bệnh "
    elif 25<=bmi<=29.9:
        return "Có nguy cơ"
    elif 30<=bmi<=34.9:
        return "Nguy cơ"
    elif 35<=bmi<=39.9:
        return "Nguy cơ cao"
    elif bmi>=40:
        return "Nguy hiểm"
print(NguyCoBenh(bmi))
