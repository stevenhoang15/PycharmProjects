print("Bảng cửu chương:")
for a in range(1,11):
    for b in range(2,10):
        line=f"{b}x{a:>2}={a*b:>2} | "
        print(line,end="\t")
    print()