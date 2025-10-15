class Rectangle:
    def __init__(self, length, width):

        if length <= 0 or width <= 0:
            self.length = 1
            self.width = 1
        else:
            self.width= width
            self.length= length

    def rectangle_area(self):
        return self.length * self.width

    def rectangle_perimeter(self):
        return 2 * (self.length + self.width)
    def __str__(self):
        return f'矩形的长为{self.length},宽为{self.width}，面积是{self.rectangle_area()},周长是{self.rectangle_perimeter()}。'
    def is_square(self):
        return self.length == self.width
r1 = Rectangle(10,100)
print(r1)
print(r1.is_square())