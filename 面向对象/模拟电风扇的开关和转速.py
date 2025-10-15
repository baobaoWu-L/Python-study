class Fan:
    SLOW = 1
    MEDIUM = 2
    FAST = 3
#     def __init__(self,speed=1,on=False,radius=5,color='blue'):
#         self.radius=int(radius)
#         self.on=bool(on)
#         self.speed=int(speed)
#         self.color=str(color)
#     def __str__(self):
#         if self.on:
#             return f'风扇速度是{self.speed},颜色是{self.color},半径是{self.radius}'
#         else:
#             return f'风扇颜色是{self.color},半径是{self.radius},风扇关闭'
# Fan1=Fan(Fan.FAST,True,10,color='red')
# Fan2=Fan(on=False,color='blue')
# print(Fan1)
# print(Fan2)

# 追加一个内容：写一个类方法，返回或者打印风扇的所有速度对应的值，即1，2，3
    @classmethod
    def show(cls):
        print(cls.SLOW)
        print(cls.MEDIUM)
        print(cls.FAST)
show = Fan()
show.show()

