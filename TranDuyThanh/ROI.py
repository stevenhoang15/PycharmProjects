def ROI(doanh,chi):
    return (doanh-chi)/chi
def GoiY(roi):
    if roi>=0.75:
        return "Nên đầu tư"
    return "Không đầu tư"
doanh=float(input("Nhập doanh thu:"))
chi=float(input("Nhập chi phí:"))
roi=ROI(doanh,chi)
print(f"Tỷ lệ ROI là:{roi}")
print(GoiY(roi))
