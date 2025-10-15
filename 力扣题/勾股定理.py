a = int(input ("请输入第一条边："))
aa = (a * a)
print(aa)
b = int(input ("请输入第二条边："))
bb = (b * b)
print(bb)
c = int(input("请输入第三条边："))
cc = (c * c)
print(cc)
d = aa + bb == cc
e = aa + cc == bb
f = bb + cc == aa
g = bb + aa == cc
h = cc + bb == aa
i = cc + aa == bb

print('此公式成立')
if aa + bb == cc:
    print(d)
else:

    if aa + cc == bb:
        print(e)
    else:

        if  bb +cc == aa:
            print(f)
        else:


            if bb + aa == cc:
                print(g)

            else:

                if cc + bb == aa:
                    print(h)
                else:

                    if cc + aa == bb:
                       print(i)
                    else:
                        print("此公式不成立")





