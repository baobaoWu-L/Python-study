class Queue:
    def __init__(self):
        self._items = []  # 我们用一个空列表来模拟队列

    def is_empty(self) -> bool:  # 判断队列是否为空
        return not bool(self._items)

    def push(self, item):
        self._items.append(item)

    def pop(self):
        return self._items.pop(0)

    def peek(self):
        return self._items[0]

    def size(self):
        return len(self._items)

# q = Queue()
# q.push(1)
# q.push(2)
# print()
# print('队列空不空?', q.is_empty())
# print('队列里有个元素？', q.size())
# print(q.pop())
# print(q.pop())
# print('队列空不空?', q.is_empty())
# print('队列里有个元素？', q.size())