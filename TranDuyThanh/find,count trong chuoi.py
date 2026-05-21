
s="C:/Manchester/United/anh.pjg"
print(s.find('p'))
print(s.count('n'))
print(len(s))
print(s.count('e',15,27))
d="D:/tailieu/python/lamchupython.pdf"
print(d[2:])
print(d[:2])
print(d[:-2])
print(d[-2:])
print(d.rfind('/'))
print(d[6:11])
print(d.split('/'))
a=d.splitlines()
for b in a:
    print(b,"o:",b.count("o"))
c="""sv01-nguyen van hoang-15/01/2003
sv02-nguyen thi an-19/01/2003
sv03-hoang minh vu-20/01/2003"""
mangSV=c.splitlines()
print(mangSV)
for v in mangSV:
    if len(mangSV)==3:
        print(v)
