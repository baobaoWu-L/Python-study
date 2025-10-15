from threading import Thread, Condition
import time
import random
cond = Condition()
# 2. 银行账户类（封装）
# 要求：
# 1. 定义 BankAccount 类，包含：
#    - 账户号（account_number）
#    - 账户余额（balance，初始为 0）
#    - 开户人姓名（owner）
# 2. 方法：
#    - deposit(amount)：存钱，余额增加。
#    - withdraw(amount)：取钱，余额减少（余额不足时报错）。
#    - get_balance()：返回余额。
# 3. 要求所有属性私有化（用 __balance 等形式），通过方法访问。
# class BankAccount:
#     def __init__(self,account_number,owner,balance=0):
#         self.account_number = account_number
#         self.owner = owner
#         self.balance = balance
#     def deposit(self,amount=0):
#         self.balance += amount
#         return amount
#
#     def withdraw(self,amount=0):
#         if self.balance >= amount:
#             self.balance -= amount
#             return amount
#         else:
#             return '余额不足'
#
#     def get_balance(self):
#         return self.balance
#     def __str__(self):
#         return f'账户{self.account_number},余额{self.balance},存入{b.deposit(900)},取出{b.withdraw(200)},余额还剩{b.get_balance()}'
#
# b = BankAccount('123456',100,100)
# print(b)



#线程
# 不允许这个模块里有任何变量，所有变量要在类里面
from threading import Condition, Thread


class Account:  # 注意这个Account不是线程，不继承
    def __init__(self):
        self.balance = 0
        self.cond = Condition()

    def deposit(self, amount):# 存钱方法
        with self.cond:
            self.balance += amount
            print('正在存入,请稍等')
            print(f'存入{amount}块钱,余额还剩{self.balance}')
            print('存入成功')
            self.cond.notify()

    def withdraw(self, amount):  # 取钱方法
        with self.cond:
            while self.balance < amount:
                print('正在取出')
                print(f'取出{amount}块钱,但钱不够，余额还剩{self.balance}')
                print('取出完成')
                self.cond.wait()
            self.balance -= amount
            print(f'取出{amount}块钱，余额还剩{self.balance}')
            print('取出完成')


class DepositTask(Thread):  # 存钱线程
    def __init__(self,account: Account):
        super().__init__()
        self.account = account
    def run(self):
        while True:
            amount = random.randint(1,100)
            self.account.deposit(amount)

            time.sleep(3)






class WithdrawTask(Thread):  # 取钱线程
    def __init__(self,account: Account):
        super().__init__()
        self.account = account
    def run(self):
        while True:
            amount = random.randint(1,100)
            self.account.withdraw(amount)

            time.sleep(3)



if __name__ == '__main__':
    acc = Account()
    t1 = DepositTask(acc)
    t2 = WithdrawTask(acc)
    t1.start()
    t2.start()
    t1.join()
    t2.join()
























