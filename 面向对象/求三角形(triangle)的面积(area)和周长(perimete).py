# 练习：求三角形(triangle)的面积(area)和周长(perimete)
# 写一个三角形类，里面包含三个边a，b和c。
# 写构造函数，给三个边赋值，但是需要检查是否合法，如果不合法就将a，b，c设置为2，2，3
# 写两个函数，求面积（sqrt()可以开平方）和周长。
# 打印一个三角形的时候，要出现“三角形的三边是3，4，5。面积是xxx，周长是xxx。”
import math
class Triangle:
    def __init__(self, side1, side2, side3):
        self.side1 = side1
        self.side2 = side2
        self.side3 = side3
        if side1 + side2 > side3 and side2 + side3 > side1 and side3 + side1 > side2:
            print('',end='')
        else:
            self.side1= 2
            self.side2= 2
            self.side3= 3


    def triangle_area_heron(self,side1, side2, side3):
        """海伦公式：已知三边求面积"""
        p = (side1 + side2 + side3) / 2
        return math.sqrt(p * (p - side1) * (p - side2) * (p - side3))

    def triangle_perimeter(self, side1, side2, side3):
        """三边求周长"""
        return side1 + side2 + side3
    def __str__(self):
        return f'三条边是{self.side1} {self.side2} {self.side3}，面积是{p1.triangle_area_heron(self.side1, self.side2, self.side3):.2f},周长是{p1.triangle_perimeter(self.side1, self.side2, self.side3):.2f}。'
p1 = Triangle(int(input('请输入第一条边:')), int(input('请输入第二条边:')), int(input('请输入第三条边:')))
print(p1)
p2 = Triangle(int(input('请输入第一条边:')), int(input('请输入第二条边:')), int(input('请输入第三条边:')))
print(p2)

