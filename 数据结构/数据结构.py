from Deque import Deque
from typing import Any
class Stack:
    def __init__(self):
        self._items = Deque()

    def is_empty(self) -> bool:
        return self._items.is_empty()

    def push(self, item: Any) -> None:
        self._items.add_front(item)

    def pop(self) -> Any:
        return self._items.remove_front()

    def peek(self) -> Any:
        return self._items

    def size(self) -> int:
        return self._items.size()



class Queue:
    def __init__(self):
        self._items = Deque()

    def is_empty(self) -> bool:
        return self._items.is_empty()

    def enqueue(self, item: Any) -> None:
        self._items.add_front(item)

    def dequeue(self) -> Any:
        return self._items.remove_front()

    def size(self) -> int:
        return self._items.size()


