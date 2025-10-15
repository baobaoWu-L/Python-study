
import heapq
h = [3, 1, 4]
heapq.heapify(h)   # 转换为堆
print(h)           # [1, 3, 4]
heapq.heappush(h, 2)
heapq.heappush(h, 6)
heapq.heappush(h, 7)
print(heapq.heappop(h))  # 1
print(h)

from threading import Thread

def worker(name):
    for i in range(1, 61):
        print(f"线程{name}正在循环第{i}次.")

# 创建两个线程。target参数表示线程要执行的目标函数，args表示传递给worker的参数
t1 = Thread(target=worker, args=('A',))
t2 = Thread(target=worker, args=('B',))
# 创建线程后并不代表线程执行了

# 启动线程，t1和t2一旦启动都会同时执行
# 多线程和以往程序都不一样，他们打破了既有程序的执行流程（顺序执行）
t1.start()
t1.join()
t2.start()

# 主线程会继续执行自己的代码


 # join表示让主线程一定等待t1执行完毕
t2.join() # join表示让主线程一定等待t2执行完毕