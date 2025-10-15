from threading import Thread,Condition
cond = Condition()

#Condition方法
class PrintNum(Thread):
    def __init__(self, name):
        super().__init__()
        self.name = name
    def run(self):
        for i in range(1, 6):
            with cond:
                print(f'{i}',end=' ')
                cond.notify()# 释放另一个因为这个cond阻塞的线程
                cond.wait() # wait是指当前线程自我阻塞（把自己锁起来）
        with cond:# 防止对方正好在 wait() 中卡住
            cond.notify_all()# 释放所有因为这个条件阻塞的进程

class PrintChar(Thread):
    def __init__(self, name):
        super().__init__()
        self.name = 'ABCDE'
    def run(self):
        for i in self.name:
            with cond:
                print(f'{i}',end=' ')
                cond.notify()# 释放另一个因为这个cond阻塞的线程
                cond.wait() # wait是指当前线程自我阻塞（把自己锁起来）
        with cond:# 防止对方正好在 wait() 中卡住
            cond.notify_all()# 释放所有因为这个条件阻塞的进程
# 打破初始僵局（若 notify 发生时没人等待，不影响后续）
with cond:
    cond.notify()
t3 = PrintNum('三')
t4 = PrintChar('四')
t3.start()
t4.start()
t3.join()
t4.join()


turn = None  # 控制当前是谁的回合
class PrintNum(Thread):
    def run(self):
        global turn
        for i in range(1, 6):
            with cond:
                if turn is None:
                    turn = 'num'
                while turn != "num":
                    cond.wait()
                print(f'{i}', end='')
                turn = "char"
                cond.notify()


class PrintChar(Thread):
    def run(self):
        global turn
        for c in "ABCDE":
            with cond:
                if turn is None:
                    turn = 'char'
                while turn != "char":
                    cond.wait()
                print(f'{c}', end='')
                turn = "num"
                cond.notify()
t1 = PrintNum()
t2 = PrintChar()
t1.start()
t2.start()
t1.join()
t2.join()


# turn = "num"  # 控制当前是谁的回合
# class PrintNum(Thread):
#     def run(self):
#         global turn
#         for i in range(1, 6):
#             with cond:
#                 while turn != "num":
#                     cond.wait()
#                 print(i, end="",)
#                 turn = "char"
#                 cond.notify()
#
#
# class PrintChar(Thread):
#     def run(self):
#         global turn
#         for c in "ABCDE":
#             with cond:
#                 while turn != "char":
#                     cond.wait()
#                 print(c, end="")
#                 turn = "num"
#                 cond.notify()
# t1 = PrintNum()
# t2 = PrintChar()
# t1.start()
# t2.start()
# t1.join()
# t2.join()