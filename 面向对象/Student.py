# 1. 学生类（基础）
# 要求：
# 1. 定义一个 Student 类，包含以下属性：姓名（name）、年龄（age）、成绩（score）。
# 2. 提供方法：
#    - get_info()：返回学生的基本信息字符串，例如 "姓名: 张三, 年龄: 18, 成绩: 90".
#    - is_pass()：判断成绩是否及格（>= 60），返回布尔值。
# 3. 实例化 3 个学生对象，并调用方法验证。
class Student:
    def __init__(self, name, age,score):
        self.name = name
        self.age = age
        self.score = score
    def __str__(self):
        return f'学生{self.name},年龄:{self.age},成绩:{self.score}'
    def is_pass(self):
        if self.score >= 60:
            return True
        else:
            return False
s = Student('John', 23,60)
print(s)
print(s.is_pass())

