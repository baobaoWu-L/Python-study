# 不允许这个模块里有任何变量，所有变量要在类里面
import time
from threading import Condition, Thread
from random import uniform, randint

class Buffer:
    def __init__(self, cap = 1): # cap表示list容量 是最大上限 不能变
        self.buffer = []  # 此处就是缓冲区
        self.cap = cap  # 生产者生产的时候1个元素就算满
        self.condition = Condition()

    def get(self):
        with self.condition:
            while len(self.buffer) <= 0:
                print(f'⚠️缓冲区已空，停止消费')
                self.condition.wait()
            _ = self.buffer.pop(0)
            self.condition.notify()
            return _

    def put(self, value):
        with self.condition:
            while len(self.buffer) >= self.cap:
                print('⚠️缓冲区已满，停止生产')
                self.condition.wait()
            self.buffer.append(value)
            self.condition.notify()


class Producer(Thread): # 生产者线程，每次生产一个随机数即可
    def __init__(self, buffer):
        super().__init__()
        self.buffer = buffer

    def run(self):
        while True:
            _amount = randint(1, 10)
            self.buffer.put(_amount)
            print(f'生产了{_amount}，数量是{len}，全部内容是{Buffer}。', flush=True)

class Consumer(Thread): # 消费者线程，消费就是取出这个随机数即可
    def __init__(self, buffer):
        super().__init__()
        self.buffer = buffer

    def run(self):
        while True:
            print(f'消费了{self.buffer.get()}。', flush=True)


if __name__ == '__main__':
    b = Buffer()
    producer = Producer(b)
    consumer = Consumer(b)
    producer.start()
    consumer.start()
    producer.join()
    consumer.join()
