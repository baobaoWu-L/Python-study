from threading import Thread,Condition
cond = Condition()# 此处一定有锁，或者说Condition内部包含锁
def worker(name):
    for i in range(1, 6):
        print(f"线程{name}正在循环第{i}次.")
t1 = Thread(target=worker, args=('一',))

t1.start()
t1.join()



class Abc(Thread):
    def __init__(self, name):
        super().__init__()
        self.name = name
    def run(self):
        for i in 'ABCDE':
            print(f'线程{self.name}正在循环第{i}次')
t2 = Abc('二')
t2.start()


import threading
import time

a_turn = threading.Event()
n_turn = threading.Event()

# 让字母先开始；如果想数字先开始，把下一行改成 n_turn.set()
a_turn.set()

def print_A():
    for _ in range(5):
        a_turn.wait()          # 等待轮到字母
        print('A', end=' ', flush=True)
        a_turn.clear()         # 本轮结束，清掉自己的事件
        n_turn.set()           # 轮到数字

def print_num():
    for i in range(1, 6):
        n_turn.wait()          # 等待轮到数字
        print(i, end=' ', flush=True)
        n_turn.clear()         # 本轮结束
        a_turn.set()           # 轮到字母

ta = threading.Thread(target=print_A)
tn = threading.Thread(target=print_num)
ta.start(); tn.start()
ta.join(); tn.join()
print()
