class Person:
    def __init__(self, name, job=None, pay=0):
        self.name = name
        self.job = job
        self.pay = pay

    def lastName(self):
        return self.name.split()[-1]

    def giveRaise(self, percent): # 百分比，是一个小于1的数值
        self.pay = self.pay * (1 + percent)

    def __repr__(self):  # repr/str此处没区别
        return f'[Person: {self.name}, {self.pay}]'
        # return '[Person: %s, %s]' % (self.name, self.pay)


class Manager(Person):
    def __init__(self, name,  pay):
        super().__init__(name, 'mgr', pay)

    def giveRaise(self, percent, bonus=0.1):
        super().giveRaise(percent+bonus)



# 创建3个员工，tom 5000，jerry 6000，ben 经理10000，
# 创建部门，将3个员工都放进去，集体涨薪
# show显示所有员工

class Development:
    def __init__(self):
        self.members = []
    def add_employee(self,person):
        self.members.append(person)

    def giveRaise(self,percent):
        for person in  self.members:
            person.giveRaise(percent)
    def show(self):
        for person in self.members:
            print(person)

tom = Person('Tom','emp',10)
tom.giveRaise(0.1)
print(tom)
jerry = Manager('Jerry', 200)
jerry.giveRaise(0.1)
print(jerry)

qj = Person('qj','emp',20)
qj1 = Person('qj1','emp',10)
zzp = Manager('zzp',10000)

s = Development()
s.add_employee(qj)
s.add_employee(qj1)
s.add_employee(zzp)
s.giveRaise(0.1)
s.show()