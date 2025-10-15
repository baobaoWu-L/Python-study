# x=int(input('请输入一个数:'))
# print('yes' if 20<x<90 else 'no')
#
# from base64 import encode
# from dataclasses import replace
# from fractions import Fraction
# from itertools import count
# from multiprocessing.connection import address_type
# from turtledemo.penrose import start

# score=int(input('请输入一个数:'))
# if score>0 or score <= 100:
#     if score >= 85 and score < 100:
#         print('优秀')
#     elif score >= 60 and score < 85:
#         print('及格')
#     else:
#         print('不及格')



# num=int(input('请输入第一个数：'))
# if num < 0:
#     print('负数')
# else:
#     if num > 0:
#         print('正数')
#
#
# num1=int(input('请输入一个数：'))
# if num1 % 2 == 0:
#     print('偶数')
# else:
#     if num1 % 2 == 1:
#         print('奇数')
#
# num2=int(input('请输入一个数：'))
# if num2 >0:
#     print('正数')
# else:
#     if num2 < 0:
#         print('负数')
#     else:
#         if num2 ==0:
#             print('该数为0')
#
# num3 = int(input('请输入第一个数：'))
# num4 = int(input('请输入第二个数：'))
# if num3 > num4:
#     print(num3)
# else:
#     if num4 > num3:
#         print(num4)
#
# num5 = int(input('请输入第一个数: '))
# num6 = int(input('请输入第二个数: '))
# num7 = int(input('请输入第三个数: '))
# if num5 > num6:
#     print(num5)
# else:
#     if num6 > num7:
#         print(num6)
#     else:
#         if num7 > num5:
#             print(num7)
#         else:
#             if num5 > num6:
#                 print(num5)
#             else:
#                 if num5 > num7:
#                     print(num5)
#                 else:
#                     if num6 > num5:
#                         print(num6)
#                     else:
#                         if num7 > num6:
#                             print(num7)
#
#
# num8 = int(input('请输入第一个数: '))
# num9 = int(input('请输入第二个数: '))
# num10 = int(input('请输入第三个数: '))
# if num8 > num9 > num10:
#     print(num8)
#     print(num9)
#     print(num10)
# elif num9 > num8 > num10:
#     print(num9)
#     print(num8)
#     print(num10)
# elif num10 > num9 > num8:
#     print(num10)
#     print(num9)
#     print(num8)
# elif num8 > num10 > num9:
#     print(num8)
#     print(num10)
#     print(num9)
# elif num9 > num10 > num8:
#     print(num9)
#     print(num10)
#     print(num8)
# elif num10 > num8 > num9:
#     print(num10)
#     print(num8)
#     print(num9)




# /*
#                    _ooOoo_
#                   o8888888o
#                   88" . "88
#                   (| -_- |)
#                   O\  =  /O
#                ____/`---'\____
#              .'  \\|     |//  `.
#             /  \\|||  :  |||//  \
#            /  _||||| -:- |||||-  \
#            |   | \\\  -  /// |   |
#            | \_|  ''\---/''  |   |
#            \  .-\__  `-`  ___/-. /
#          ___`. .'  /--.--\  `. . __
#       ."" '<  `.___\_<|>_/___.'  >'"".
#      | | :  `- \`.;`\ _ /`;.`/ - ` : | |
#      \  \ `-.   \_ __\ /__ _/   .-` /  /
# ======`-.____`-.___\_____/___.-`____.-'======
#                    `=---='
# ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
#             佛祖保佑       永无BUG
# */


# LL=str(input('请输入:?'))
# match LL:
#     case '玲玲':
#         print('诱尸玲玲')
#     case '四川':
#         print('四川芬达:没座！')
#     case '白菜':
#         print('我拿白菜炒盘菜')
#     case '烟头':
#         print('我捡起烟头抽俩口')
#     case '哦哦哦哦':
#         print('我不是阿诺')
#     case _:#
#         print('输入不正确')


# week=int(input('Enter the number of week:'))
# match week:
#     case 1|2|3|4|5:
#         print('工作')
#     case 6|7:
#         print('休息')

#循环
# i=1
# while i<=10:
#     print('hello')
#     i=i+1

# i=1
# while i<=5:
#     print('*')
#     i=i+1

# i=5
# while i > 0:
#     print(i-1)
#     i=i-1

# i = 0
# sum = 0
# while i < 5:
#     i = i + 1
#     sum = sum + i
#     print(sum)

# i = 0
# x = 1
# while i < 3:
#     i = i + 1
#     x = x*i
#     print(x)



# i = 1
# x = int(input('请输入一个数:'))
# while i <= x:
#     x = x + i
#     i = i + 1
# print(x)

# n = int(input('输入n: '))
# i = 1
# sum = 0
# while i < n:
#     i = i + 1
#     if i % 2 == 0:
#         sum = sum + i
# print(sum)
#
# x = int(input('输入一个数：'))

# i = 0
# sum = 0
# while i < 100:
#     i = i + 1
#     if i % 3 == 0:
#         sum = sum + i
#         print(sum)



# i = 1
# while i <= 3:
#     j = 1
#     while j <= 3:
#         print(j, end=' ')
#         j = j + 1
#     i = i + 1

#乘法表
# i = 1
# while i <=9:
#     j = 1
#     while j <= 9:
#         print(i,"*",j,"=",i*j,end="   ")
#         j += 1
#     print()
#     i = i + 1

# n=int(input('请输入一个数:'))
# i = 1
# con =0
# while i <= n:
#     print(i+-n)
#     i += 1

# n=int(input('请输入一个数：'))
# i = 0
# con = 0
# while i <= n:
#     i = i + 1
#     if i % 2 == 0:
#         con = con + i
# print(con)
#
# n=int(input('请输入一个数：'))
# i = 0
# con = 0
# while i <= n:
#     i = i + 1
#     if i % 3 == 0:
#         con = con + i
# print(con)


# 1. 输入一个正整数n，用循环计算：
# 1 - 2 + 3 - 4 + 5 - 6 + ... ± n 的值。
# x=int(input('输入要一个正整数：'))
# i = 1
# zheng = 0
# while i <= x:
#     if i % 2 == 0:
#         zheng = zheng - i
#     else:
#         zheng = zheng + i
#     i = i + 1
# print(zheng)


# 2. 输入一串整数（以0结束输入），用while循环求其中的最大值和最小值。
# n = int(input('请输入数字:'))
# max_n =n
# min_n = n
# sum_n = 0
# count_n = 0
# while n  != 0:
#     n = int(input('请输入数字:'))
#     if n > max_n:
#         max_n = n
#     else:
#         if n < min_n:
#             min_n = n
#
# print('最大值',max_n)
# print('最小值',min_n)




#continue语句
# for i in range(1,11):
#     if i == 9:
#      continue
#     print(i)
# else:
#     print('zxc')
#
# for i in range(1,10):
#     if i % 2 == 0:
#         continue  # 一旦执行这个语句，循环中剩余部分就不执行了，而是开始下一次循环条件的判断和执行
#     print(i)
# else:
#     print('循环正常结束')  # 执行continue不会影响执行else部分

#求这个元组里最大值
# l = (7, 3, 9, 2, 5, )
# max = 0
# for i in l:
#     if i > max:
#         max = i
# print(max)



#求元组里的和
# l = (7, 3, 9, 2, 5, )
# sum = 0
# i = 0  # i在这里表示的是下标
# while i < 6:
#     sum += l[i]
#     i += 1
# else:
#     print(sum)

# l = (7, 3, 9, 2, 5, )
# for i in l:
#     if max(l) - min(l) == i:
#
# print(i)

# print(chr(128522))
#
# #字符串理解
# x = 'abc'
# print(x)
# x = '''nm
#    sd
# 情趣
#    情趣++
#       python是世界上最好用的语言.cpp
# C++是世界上最好用的语言.py'''
# print(x)
# x = "'Tom's kid"
# print(x)
# x = "Tom\'s kid said:\"dad\""
# print(x)
# x = 'a\nb\nc'
# print(x)
# x = 'a\tb\tc'
# print(x)
# x = 'a\tb\nc\td'
# print(x)
# x = '\\t\\n'
# print(x)
#
# #打印bytes格式字符串
# s = b'Holle World'
# print(s)
# print(type(s))
#
# #将str字符串转为bytes
# s1 = '四川芬达'
# s2 = s1.encode('utf-8')
# print(s2)
# #将bytes改回str字符串
# s3 = s2.decode('utf-8')
# print(s3)
#
# ba = bytearray('没座', 'utf-8')
# print(ba)
# ba[0] = 72
# print(ba)
#
# ba = bytearray('你好', 'utf-8')
# print(ba)
# 3. 输入一个正整数n，计算并输出1+2+3+...+n的偶数和与奇数和。
# 例：输入 10 → 输出 偶数和=30，奇数和=25。
# n=int(input('请输入一个数：'))
# i = 1
# jishu = 0
# oushu = 0
# while i <= n:
#     if (i % 2 == 0):
#         oushu = oushu + i
#     else:
#         jishu = jishu + i
#     i = i + 1
# print('偶数和',oushu)
# print('奇数和',jishu)

#输入一个整数 n，计算 1 到 n 的平方和
# n = int(input('请输入一个整数：'))
# i = 1
# sum_n = 0
# while i <= n:
#     sum_n = sum_n + i*i
#     i += 1
# print(sum_n)

# 输入一个整数 n，判断它是否是质数
# x = int(input('请输入一个整数：'))
# i = 0
# while i <= x:
#     if x % 2 == 0:
#         print('不是质数')
#     else:
#         if x % 3 == 0:
#             print('质数')
#         else:
#             if x % x == 1:
#                 print('质数')
#
#             else:
#                 if x / 1 == x:
#                     print('质数')
#     i = i + 1
#     break

# n = int(input('请输入一个数：'))
# for i in range(2,n):
#     if n % i == 0:
#         break
#     else:
#         print(i)





# y = int(input('请输入一个整数：'))
# for i in range(y):
#     a = ('*')
#     b = (' ',a*y,a*y)
#     print(b)


#打印三角形
# y = int(input('请输入一个整数：'))
# i = 0
# for i in range(y):
#     a ='' * (y - i - 1)
#     b ='*' * (y -0 - i)
#     print(a+b)

# a = "abc+abc " * 10
# print(a)
# b = ("abc+abc " * 10) in "abcabcabcabc"
# print(b)
# c = 'jfjkenakjioerjqjfgkld'
# print(c.upper())
# print(c.lower())
# print(c[1:5])
# print(c)
# # c = c[1:5]
# # print(c)
# d = str(35)
# print(type(d),d)
# e = repr(35)
# print(type(e),e)
# print(c.count('k'))
# print(c.startswith('j'))
# print(c.endswith('k'))

# /*
#                    _ooOoo_
#                   o8888888o
#                   88" . "88
#                   (| -_- |)
#                   O\  =  /O
#                ____/`---'\____
#              .'  \\|     |//  `.
#             /  \\|||  :  |||//  \
#            /  _||||| -:- |||||-  \
#            |   | \\\  -  /// |   |
#            | \_|  ''\---/''  |   |
#            \  .-\__  `-`  ___/-. /
#          ___`. .'  /--.--\  `. . __
#       ."" '<  `.___\_<|>_/___.'  >'"".
#      | | :  `- \`.;`\ _ /`;.`/ - ` : | |
#      \  \ `-.   \_ __\ /__ _/   .-` /  /
# ======`-.____`-.___\_____/___.-`____.-'======
#                    `=---='
# ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
#             佛祖保佑       永无BUG
# */

# s = '四川'
# l = ['','芬达']
# r = s.join(l)
# print(r)
#
# print(list(r))
# a = ['a','b','c']
# j = ''.join(a)
# print(j)
# print(str(a))
# n = str([1,2,3])
# print(n)

# s = 'Tom   Jerry   Ben'
# print(s.split(' '))

# name='四川芬达' ; kouyu='扔什么阿坤能接什么' ; chan='没座！'
# print(f'我的名字是{name}，经常说{kouyu},说完还有{chan}')

# c = str('python'.upper().startswith('PY'))
# print(c)
#
# b = ['a','b','c']
# n = ''.join(b)
# print(n)
#
# name = 'Tom' ; age =18
# q = f'名字是：{name},年龄是：age'
# print(q)
#
# f = 3.14159
# w = (f'打印小数为:{f:.2f}')
# print(w)
#
# pi = 3.1415926
# r = f'打印小数为:{pi:7.2f}'
# print(r)
# v = str('success'.count('ss'))
# print(v)
# c = 'sdfafafafgedg'
# s = (c[9::-1])
# n = '-'.join(['a','b','c'])
# print(n)
# print('spam and eggs'.format())
# a = ('{}' and '{}'.format('spam'' and'' eggs'.format('eggs')))
# print(a)


# t = '{:10}{:>10.3f}'.format('spam', 123.456)
# print(t)

# x = 0b100_111_101_100
#
# print(x)
#
# n = (bin(2540))
# print(n)
# print(int('1010', 2))	# 将1010当作2进制数转为10进制数字
#
# n = 0o1432
# print(n)
# print(bin(n))

# from decimal import Decimal  # 照搬
# import decimal  # 照搬
#
# n = 10+(16*3)+(16*16*1)+(16*16*16*13)
# print(n)
# print(oct(53562))
#
# print(Decimal('0.1')+Decimal('0.3'))
# print(Decimal('10') / Decimal('3'))
#
# decimal.getcontext().prec=601  # 指定运算精度(总数字的位数)，600位
# a = print(Decimal('100') / Decimal('3'))
# print(3.1415926E3)


# def judge(nu2):
#     if num2 >0:
#         return True
#     else:
#         if num2 < 0:
#             return False
#         else:
#             return 0
#
# num2=int(input('请输入一个数：'))
# result=judge(num2)
# print(result)



# def zifu(zifu1,n):
#     i = 0
#     while i < n:
#         print(zifu1)
#         i = i + 1
# zifu1 = str(input('请输入字符：'))
# n = int(input('请输入一个数：'))
# zifu(zifu,n)

# 写一个函数is_positive(num: int) -> str，判断一个数是正数、负数还是零。
# def is_positive(num: int) -> str:
#     if num >0:
#         return '正数'
#     else:
#         if num < 0:
#             return '负数'
#         else:
#             return '0'
#
# num=int(input('请输入一个数：'))
# result=is_positive(num)
# print(result)

# 写一个函数to_bases(n: int)，返回十进制整数在二进制、八进制和十六进制下的字符串。
# def to_bases(n: int):
#
#     print(bin(n))
#     print(oct(n))
#     print(hex(n))
# n = int(input('请输入一个数'))
# print(to_bases(n))

# 写一个函数is_leap(year: int) -> bool，判断某个年份是否为闰年。

# def is_leap(year: int) -> bool:
#     if(year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
#         return True
#     else:
#         return False
# year = int(input('请输入一个年份：'))
# result = is_leap(year)
# print('闰年' if result else '平年')



# 写一个函数sum_fraction(a: Fraction, b: Fraction) -> Fraction，返回两个分数的和。
# def sum_fraction(a: Fraction, b: Fraction) -> Fraction:
#     return Fraction(a+b)
# a = Fraction(1, 2)
# b = Fraction(3, 4)
# print(sum_fraction(a, b))

# 写一个函数 factorial(n: int) -> int，返回 n 的阶乘。
# def  factorial(n: int) -> int:
#     if n == 0:
#         return 1
#     return n * factorial(n - 1)
# n = int(input('请输入一个数：'))
# print(factorial(n))


# def factorial(n:int) -> int:
#     i = 0
#     for i in range(1,n+1):
#         n = n * i
#     i = i + 1
#     return factorial(n)
#
# print(factorial(3))









# from fractions import Fraction
# x=Fraction(1, 3)
# y=Fraction(4, 6)
# print(x)        # 结果是1/3，此处是str类型的字符串输出
# print(x+y)      # 结果是1/3，此处是str类型的字符串输出

# def f(x,y,z):
#     print(x,y,z)
# f(1,2,3) m
# f(1,y=3,z=9)


# 可变数量参数
# def f(*args,**kwargs):
#     print (args, kwargs)
# f('*','*',1,x=2,y=3,z=4)
# f(*(1,2,3),**{'x':'四川','y':'芬达'})
# f({1,2,3})
# f({'x':1,'y':2,'z':3})
#




# l = lambda x,y: x+y
# print(l(1,2))


# def h(x, y,* ,z): print(x, y, z)    # 函数f只有三个参数，即x，y和z
# h(1, 2,z=1)

# def main(x,y):
#     return  x + y
# x = int(input('输入第一个数：'))
# y = int(input('输入第二个数：'))
# m = main(x,y)


#推导式
# l = [i+i for i in range(1,11)]
# print(l)
#
#

#可变数量参数
# def f(x, y=2, *args, **args1):
#         print(x, y, args, args1)
# f(1)


#迭代器
# l = ['四川','芬达','没座','水池里面丢手绢','别墅里面没座','吴京让地球流浪','我让中国移动','坦克你没有后视镜的','还有黑哥们的语言是不通的',]
# it = iter(l)
# print(next(it))
# print(next(it))
# print(next(it))
# print(next(it))
# print(next(it))
# print(next(it))
# print(next(it))
# print(next(it))
# print(next(it))



# def g(**cv):
#     print(cv)
# g({'x':1,'y':2,'z':3})


#生成器
# g = (x*x for x in range(1,10))
# print(next(g))
# print(next(g))
# print(next(g))

#生成器函数
# def func(num):
#     for i in range(1, num+1):
#         yield i * i  # 此处不能用return，需要使用yield，表示产生一个结果，但是函数还要继续运行下去。
#
# g = func(5)
# print(next(g))
# print(next(g))
# print(next(g))
# #新语法
# def func1(num):
#     yield from range(1, num+1)






#     return Fraction(a+b)
# a = Fraction(1, 2)
# b = Fraction(3, 4)
# print(sum_fraction(a, b))


#8月26作业
# def f(x, *, y, z=3):
#     print(x, y, z)
# f(1,y=5,z=7)

# def v(*args, **kwargs):
#     print(args, kwargs)
# v(*(1,2,3),**{'x':1,'y':2,'z':3})
#
#
# def f(*args, **kwargs):
#     print(args, kwargs)
# f(*(1,2,3),**{'x':4,'y':5})

# l = lambda x,y,z:x+y+z
# print(l(1,2,3))

# l = [i * i for i in range(1, 6) if i % 2 == 0]
# print(l)

# l1=[] # 先准备一个空列表l1
# for i in range(1, 6):
#     if i % 2 == 0:
#         l1.append(i*i)  # append表示向l1中添加新元素
# print(l1)


# def digui(n):
#     if n == 1:
#         return 1
#     else:
#         return (n - 1) * n
# n = int(input())
# print(digui(n))
# x = 1


# def n():
#     i = 2
#     print(x,i)
#
# n()

# print = 1

# def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
#     l = list1 + list2
#     return l
# print(mergeTwoLists([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15],[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15],[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]))
#
# def outer(x):
#     out = x
#     def inner(y):
#         nonlocal out     # nonlocal表示外层函数中的变量
#         print(out)       # 此处体现了nonlocal可以访问外层作用域中的变量out
#         out = y          # 此处体现了nonlocal可以修改外层作用域中的变量out
#         print(out)
#     return inner
#
# f = outer(1)
# f(2)
#
# def f(n):
#     num = n
#     def v(m):
#         nonlocal num
#         print(num)
#         num = m
#         print(num)
#     return v
# f = f(2)
# f(3)


# f1 = open('file.txt', 'w') # w表示覆盖写，文件以前内容丢失
# f1.write('四川\n')  # 此处表示这个hello要被写入文件
# f1.write('芬达说:\n')
# f1.write('没座！\n')
# f1.flush()
# f1.seek(0)
# print(f1.readline(),end='')
# print(f1.readline(),end='')
# print(f1.readline(),end='')
# f1.close()
# with open('file.txt','r+') as f1:  # with叫上下文管理器
    # for l in f1:
    #     print(l, end='')
# with会自动调用f的close来关闭一个文件，这是一个推荐写法


# x = 'spam'
# y = 99
# z = ['eggs']
# print(x, y, z, end='\n\n\n', sep='...', file=open('myfile.txt', 'w'))
# print(x, y, z, end='\n\n\n', sep='...')

# import sys
# length = sys.stdout.write('hello, world\n')
# # sys.stdout.write就是print语句背后的操作
# print(length) # length只是一个变量的名字，表示输出字符的数量
#
# std = sys.stdout  # 将默认的stdout值保存到一个变量里，这个默认值就是在屏幕上输出
# sys.stdout = open('aaaaa.txt', 'w')
# # 只要给sys.stdout赋值，就可以改变print输出的位置
# print('hello, world')
# print('hello, world')
# sys.stderr.write('hello, world\n') # 标准错误流，特点是一般以红色输出
# sys.stdout = std  # 此处后面的输出又改回到了屏幕上
# print('hello, world1')
# print('hello, world1')




# y = 1
# def f():
#     global y
#     y = y + 1
# f()
# print(y)

# x = 0
# def outer():
#     x = 1
#     def inner():
#         global x
#         x = 2
#     inner()
#     print(x)
# outer()
# print(x)

# def outer():
#     def inner():
#         nonlocal z
#         z = 3
#     inner()
# outer()

# f = open('hello.txt', 'w')
# f.write('0123456789\n')


# f = open('hello.txt', 'r+')
# f.write('abc')
# f.seek(0)
# print(f.readline(), end='')
# f.close()

# x=1
# y=2
# z=3
# print(x, y, z, sep='...', file=open('out.txt', 'w'))


# import sys
# temp = sys.stdout
# sys.stdout = open('log.txt', 'w')
# print('A', 'B', sep='-', end='*')
# sys.stdout = temp
# print('C')

# class Apple:
#     def __init__(self,name = '',sb=''):
#         self.name = name
#         self.sb = sb
#     def __str__(self):
#         return f'{self.sb}{self.name}'
#
#     def apple(self):#方法
#         if input('输入Apple:') == 'Apple':
#             for i in range (1,6):
#                 print('Apple')
#         else:
#             print('Not Apple')
#     # def ac(self):
#     #     for i in range(1,11):
#     #         print(f'{self.sb}{self.name}')
#     #         print(f'{self.sb}总是{self.name}')
#     #         break
#
# A = Apple('漆靖','SB')
# print(A)
# # A.name = '漆靖'
# # A.sb = 'SB'
# A.apple()

# class Cat:
#     def __init__(self, name='', age=0):  # __init__是固定名字叫做构造函数/方法
#         self.name = name  # 在这个类里面添加变量name，值暂时是None
#         self.age = age  # 在这个类里面添加变量age，值暂时是None
#
#     def __str__(self):  # 当我们写了__str__之后，打印对象的时候就会自动调用这个方法
#         # 这个方法必须返回str类型
#         return f'这只猫叫{self.name}, 年龄是{self.age}。'
#
#     def eat(self):  # 当一个函数放入类之后，更愿意被叫方法
#         # 而且这个方法的第一个参数必须是self，self表示当前这个类自身
#         print(f'{self.name}在吃。')
#
# c1 = Cat('Tom', 1)  # 此处实际上调用了__init__这个构造函数来产生对象
# print(c1)
#
# c2 = Cat('Jerry', 3)  # 此处实际上调用了__init__这个构造函数来产生对象
# print(c2)
#
# class Cat:
#     i = 1  # 这个变量的写法表示他是一个类级别的变量（属于类而不属于对象），‼️静态变量
#
# c1 = Cat()
# c1.i = 100  # 此处的i等于是硬生生加入对象c1的，是c1所特有的，是c2没有的
# print("c1.i:", c1.i)
# print('Cat.i:', Cat.i)  # 静态变量用类名进行调用就可以了
# Cat.i = 666
#
# c2 = Cat()
# print("c2.i:", c2.i)
# # 没有自己的就用共有的，有自己的就直接用

# class progress:
#     i = 1
#     @classmethod
#     def abc(cls):
#         cls.i += 1
#         return cls.i
#
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age
#     def __str__(self):
#         return f'我的名字是{self.name},年龄是{self.age}'
#
# A = progress('四川芬达',35)
# print(A)
# print(A.abc())

# class CM:
#     def __enter__(self):
#         print('enter')
#         return 'X'
#     def __exit__(self, exc_type, exc, tb):
#         print('exit')
#
# with CM() as v:
#     print('in', v)
# print('done')


# class sb:
#     name = 'qijing'
#     @classmethod
#     def qijing(cls):
#         a = cls.name
#         b = f'我的名字是{cls.name}'
#         print(a,b)
#
# sb.qijing()
#
#
# class nb:
#     def __init__(self, num1, num2):
#         self.num1 = num1
#         self.num2 = num2
#     def numbers(self):
#         return self.num1 + self.num2
# nb1 = nb(1, 2)
# print(nb1)

# 练习：水壶（WaterBottle）类
#
# 功能要求
# 	1.	类常量（类属性）
# 	•	SMALL = 350、MEDIUM = 500、LARGE = 750（单位：毫升）
# 	•	DEFAULT_BRAND = "Aqua"（默认品牌）
# 	2.	构造函数
# 	•	__init__(self, capacity_ml=None, current_ml=None, brand=None)
# 	•	规则：
# 	•	capacity_ml 默认用 MEDIUM
# 	•	current_ml 默认装满（等于 capacity_ml）
# 	•	合法性检查：容量与当前量都应为非负整数，且 current_ml <= capacity_ml；否则做合理修正（例如超出就截断为容量，负数改 0）
# 	•	brand 为空时使用 DEFAULT_BRAND
# 	3.	实例方法
# 	•	drink(self, amount_ml)：喝水，减少 current_ml，不得低于 0；返回实际喝到的毫升数
# 	•	refill(self, amount_ml=None)：加水；若 amount_ml 为空则直接加满，否则按量加至不超过容量；返回实际加入的毫升数
# 	•	empty(self)：把水壶清空（current_ml 置 0）
# 	4.	__str__(self)
# 	•	返回字符串："{brand} 水壶：{current_ml}/{capacity_ml} ml"
# 	5.	类方法（至少实现两种）
# 	•	@classmethod def set_default_brand(cls, brand): 修改全局默认品牌（影响之后新建的实例）
# 	•	@classmethod def small(cls): 返回一个小号（SMALL 容量）的水壶实例，品牌用当前 DEFAULT_BRAND
# 	•	（可选）@classmethod def large(cls, brand=None): 返回一个大号水壶，品牌可选，默认用 DEFAULT_BRAND
#
# 进阶-@建议做一下
# 	6.	统计：用类属性 created_count = 0 统计累计创建了多少个水壶；在构造函数中自增；提供
# @classmethod def stats(cls): 返回或打印 "已创建 {created_count} 个水壶"

class WaterBottle:
    SMALL = 350
    MEDIUM = 500
    LARGE = 750#（单位：毫升）
    DEFAULT_BRAND = "Aqua"
    CREATED_COUNT = 0
#     def __init__(self, capacity_ml=MEDIUM, current_ml=MEDIUM, brand=None):
#         if current_ml <= capacity_ml != 0 and current_ml != 0:
#             self.capacity_ml = capacity_ml
#         else:
#             self.capacity_ml = current_ml
#         self.current_ml = current_ml
#         self.brand = WaterBottle.DEFAULT_BRAND
#     def drink(self,amount_ml):
#         amount_ml = self.capacity_ml - self.current_ml
#
#         return amount_ml
#     def refill(self, amount_ml=None):
#         if self.capacity_ml == 0:
#             self.capacity_ml = WaterBottle.LARGE
#         else:
#             self.capacity_ml = self.capacity_ml - amount_ml
#         return amount_ml
#
#     def empty(self):
#         return self.capacity_ml == 0
#     def __str__(self):
#         return f"{self.brand} 水壶：{self.current_ml}/{self.capacity_ml} ml"
# w1 = WaterBottle(20,10)
# print(w1)
#     @classmethod
#     def set_default_brand(cls, brand):
#         cls.DEFAULT_BRAND = brand
#         return brand
#     @classmethod
#     def small(cls):
#         print(cls.SMALL, cls.DEFAULT_BRAND)
#     @classmethod
#     def large(cls, brand=None):
#         print(cls.LARGE, cls.DEFAULT_BRAND)
#
#     @classmethod
#     def created_count(cls):
#         cls.CREATED_COUNT += 1
#         return cls.CREATED_COUNT
#     @classmethod
#     def stars(cls):
#         print(cls.CREATED_COUNT)
#
#
#
# print(WaterBottle.set_default_brand("qj"))
# s = WaterBottle
# s.small()
# s.large()
# a = s.created_count()
# b = s.created_count()
# c = s.created_count()
# d = s.created_count()
# print(a,b,c,d)
# s.stars()

#
# class Num1:
#     def __init__(self, num):
#         self.num = num
#     def __num1(self):
#         print(self.num)
# s1 = Num1('2')
# # s.__num1()
# s1._Num__num1()


# class Cat:
#     def __init__(self, name):
#         self.name = name
#
#     def __f(self):  # 双下划线开头表示私有
#         print(self.name)
#
#     def g(self):
#         self.__f()  # 私有和受保护一样都是类里面自己用
#
# c1 = Cat('cat')
# # c1.__f() # 私有在外面“稍微强制了一点”，此处运行报错
# # 下面的做法就属于“稍微强制不让用”，但是我用了特殊技巧“非要使用”
# # 非要用私有：对象/类._类名__私有内容
# c1._Cat__f()  # 所谓的“稍微强制”也可以有办法强行用私有

# class Animal:
#     def __init__(self, name, age):
#         self.name = name; self.age = age
#     def __str__(self):
#         return f"{self.name}{self.age}岁了。"
# class Cat(Animal):
#     def sleep(self):
#         print(f"{self.name}正在睡觉。")
# tom = Cat("Tom", 1)
# print(tom)
# tom.sleep()






# class A:
#     def a(self):
#         print('A')
# class B:
#     def b(self):
#         print('B')
# class C(A,B):  # 多重继承的语法
#     pass
#
# c = C()
# c.a()
# c.b()



# class Animal:
#     pass
# class Dog(Animal):
#     pass
#
# dog = Dog()
# animal = Animal()
# # isinstance函数的含义是判断第一个参数是否是第二个参数的实例（对象）
# print(isinstance(Dog(), Dog))
# print(isinstance(dog, Dog))     # True
# print(isinstance(animal, Animal))   # True
# print(isinstance(dog, Animal))  # True ✅ 子类也是父类实例
# print(isinstance(animal, Dog))  # False ❌父类的对象不是子类的实例



# 多态和鸭子类型
# 多态指的是：同一个方法调用，可以作用于不同类型的对象上，表现出不同的行为。
# 通俗讲：“看起来像鸭子，叫起来像鸭子，那它就是鸭子。” 这就是 Python的鸭子类型（Duck Typing）精神。
# 不管Dog还是Cat，只要实现了speak()方法，make_it_speak()就能工作，这就是多态。
# class Dog:
#     def speak(self):
#         return "Woof!"
#
# class Cat:
#     def speak(self):
#         return "Meow!"
#
# class Frog:
#     pass
#
# def make_it_speak(animal):
#     print(animal.speak())  # 多态
#     # 我写了一个animal.speak()，我只要求参数的animal自带speak就行，不做任何强制限制，这就是鸭子精神
#
# make_it_speak(Dog())  # Woof!
# make_it_speak(Cat())  # Meow!
#
# class S:
#     cnt = 0
#     @classmethod
#     def inc(cls):
#         cls.cnt += 1
#     @staticmethod
#     def times2(n):
#         return n * 2
#
# s1 = S(); s2 = S()
# s1.inc(); S.inc()
# print(S.cnt, s1.cnt, s2.cnt, S.times2(3), s1.times2(4))




# class X:
#     def __str__(self):
#         return '123'
#
# print(X())
#
# class P:
#     def __init__(self):
#         self.name = "P"
#
# class Q(P):
#     def __init__(self):
#         self.color = "red"
#     def show(self):
#         print(self.name, self.color)
#
# q = Q()
# q.show()




#异常
# try:
#     n = int(input('请输入年龄'))
#
#     if n == 20:
#
#         print('20')
#     else:
#         print('输入不符合')
#         if n == 0:
#             raise ZeroDivisionError('输入不能为零或字符串')
# except ValueError as e:
#     print('输入不对，请重新输入')
# except ZeroDivisionError as e:
#     print('输入的数不能为0，更改为默认值10')
#     n = 10
# except Exception as e:
#     print('万能报错')
#     print(n)


# x = int(input('请输入第一个数:'))
# x1 = int(input('请输入第二个数:'))
# class Point:
#     def __init__(self):
#         self.x= x
#         self.y= x1
#     def __str__(self):
#         return f'({self.x},{self.y})'
# p1 = Point()
# print(p1)
#
# n = int(input('请输入第一个数:'))
# n1 = int(input('请输入第二个数:'))
# class Opoint:
#     def __init__(self):
#         self.x= n
#         self.y= n1
#     def __str__(self):
#         return f'({self.x},{self.y})'
#     def __add__(self, other):
#
#
#
# p2 = Opoint()
# print(p2)
# l = p1 + p2
# print(l)
# class P:
#     def __init__(self): self.x=1
#     def __enter__(self):
#         print("enter"); return self
#     def __exit__(self, et, ev, tb):
#         print("exit", et is not None); return True # 不返回值
# p = P()
# with p as q:
#     print(q is p)
#     raise IndexError("boom")
# print(p.x)
#
#
# def safe_div(a, b):
#     if a / b == 0:
#         raise ZeroDivisionError
#     return a / b
#
# try:
#     int("u")
# except ValueError and TypeError as e:
    ...

# def repeat(n):
#     def decorator(func):
#         def wrapper(*args, **kwargs):
#             for _ in range(n):
#                 func(*args, **kwargs)
#         return wrapper
#     return decorator
#
# @repeat(3)
# def hello():
#     print("Hello!")
#
# hello()

# class my_wrapper:
#     def __init__(self, func):
#         self.func = func
#
#     def __call__(self, *args, **kwargs):
#         # args表示被修饰函数的位置参数，kwargs表示被修饰函数的名字参数
#         print("Before function call")
#         print('位置参数: ', args) # args结果是一个元组的形式
#         print('名字参数: ', kwargs)  # kwargs结果是一个字典的形式
#         l = list(args)
#         i = 0
#         while i < len(l):
#             if l[i] < 0:
#                 l[i] = -l[i]
#             i = i + 1
#         print('t:', tuple(l))
#         result = self.func(*l, **kwargs) # 执行原函数
#         print("After function call")
#         return result
#
# @my_wrapper
# def say(a, b,c, d):
#     print(a, b,c, d)
#
# say(1,2, c=3, d=-4)



# class Method:
#     def __init__(self, name):
#         self.name = name
#
# n = Method
#
# setattr(n, 'name','qj')
# print(getattr(n, 'name','xxx'))
#
# delattr(n, 'name')
# class Name:
#     def __init__(self):
#         self.name = 'qj'
#         self.count =100
#
#     def __getattribute__(self, name):
#         # name随便起名字叫abc也可以，它表示调用的属性的名字
#         print(f"__getattribute__ called for {name}")
#         return super().__getattribute__(name)
#         # return self.x  # 错误的，产生了循环调用
#
# n1 = Name()
# print(n1.name)
# delattr(n1, 'name')

# class Demo:
#     def __init__(self):
#         self.x = 100
#
#     def __getattribute__(self, name):
#         # name随便起名字叫abc也可以，它表示调用的属性的名字
#         print(f"__getattribute__ called for {name}")
#         return super().__getattribute__(name)
#         # return self.x  # 错误的，产生了循环调用
#
#     def __getattr__(self, name):
#         print(f"__getattr__ fallback for {name}")
#         return "default"
#
# d = Demo()
# print(d.x)       # ✅ 会触发 __getattribute__，返回 100
# print(d.y)



# class AttributeDisplay:
#     def getAttributes(self):
#         attrs = []
#         for key in self.__dict__:
#             attrs.append(f'{key}={getattr(self, key)}')
#         return ', '.join(attrs)
#
#     def __str__(self):
#         return f'[{self.__class__.__name__}: {self.getAttributes()}]'
#
#
#
# if __name__ == '__main__':
#     class FatherClass(AttributeDisplay):
#         count = 0   # 这里的count是没有self做前缀的，所以它属于类而不属于对象，即每一个对象都可以修改这个属性
#
#         def __init__(self):
#             self.attr1 = FatherClass.count + 1
#             self.attr2 = FatherClass.count
#             FatherClass.count += 1
#
#
#     class ChildClass(FatherClass):
#         pass
#
#
#     class Point:
#         __slots__ = ('x', 'y')  # 限定只能有 x 和 y 属性
#
#         def __init__(self, x: int, y: int):
#             self.x = x
#             self.y = y
#
#
#     p = Point(1, 2)
#     print(p.x, p.y)  # 1 2
#     # p.z = 3
#     print(FatherClass())
#     print(ChildClass())

# def f():
#     pass
#
# class A:
#     pass
# # 一切对象都有类型，
# print(type(f))  # <class 'function'>
# print(type(A))  # <class 'type'>
# print(type(1))
# print(type('hello'))
# print(type(f()))
# print(type(A()))
#
# c = type('MyClass',(), {'x': 5, 'foo': lambda self: print("hi")})
# my_class = c()
# print(my_class.x)
#
#
# class SingletonMeta(type):
#     _instances = {}
#     def __call__(cls, *args, **kwargs):
#         print(f"[DEBUG] __call__ for class {cls.__name__}")
#         # 如果该类已经有实例，则直接返回已有实例，否则创建新实例
#         if cls not in cls._instances:
#             print(f"[DEBUG] Creating new instance for {cls.__name__}")
#             instance = super().__call__(*args, **kwargs)
#             cls._instances[cls] = instance
#         else:
#             print(f"[DEBUG] Returning cached instance for {cls.__name__}")
#         return cls._instances[cls]
# class A:
#     pass
# # 使用这个元类的类，就变成了单例类
# class Config(metaclass=SingletonMeta):  # 此时使用上面的SingletonMeta，
#     def __init__(self, env):
#         self.env = env
#
# # 测试
# a = Config("dev")
# b = Config("prod")
#
# print(a.env)  # dev
# print(b.env)  # dev（同一个实例，初始化只执行了一次）
#
# print(a is b)  # True


# import time
#
#
# import time
#
# def now_time_info():
#     """
#     打印当前时间信息：
#     - 秒级时间戳
#     - 毫秒级时间戳
#     - 本地时间（北京时间）
#     - UTC 时间
#     """
#     ts = int(time.time())
#     ts_ms = int(time.time() * 1000)
#
#     # 本地时间（假设运行环境是北京时间）
#     local_time = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(ts))
#     # UTC 时间
#     utc_time = time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime(ts))
#
#     print("秒级时间戳：", ts)
#     print("毫秒级时间戳：", ts_ms)
#     print("北京时间：  ", local_time)
#     print("UTC 时间： ", utc_time)
#
#
# 示例
# now_time_info()



















