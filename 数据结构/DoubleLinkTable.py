from LinkTable import LinkTable
from typing import Any,Optional
class DoubleLinkTable:
    def __init__(self):
        self._front : Optional[LinkTable] = None# 前一个元素的引用
        # self._self : any = date# 当前元素内容
        self._back : Optional[LinkTable] = None# 后一个元素的引用
        self._size : int = 0

    def __len__(self) -> int:
        return self._size

    def is_empty(self) -> bool:
        return self._size == 0

    def add_front(self,data:Any) -> None:
        _node = LinkTable(data)
        if self._front is  None:# 链表中一个元素都没有
            self._front = self._back =  _node

        else:# 链表中至少有一个元素: 让新的next指向原来的头，让原来的指向新的，再改head指向新的
            _node.back = self._front# 让新的next指向原来的头
            self._front.front = _node# 让原来头的prev指向新的
            self._front = _node # 头要指向新的，头一定要最后动
        self._size += 1



    def add_back(self,data:Any) -> None:
        _node = LinkTable(data)
        if self._front is None:
            self._front = self._back = _node

        else:
            self._back.back = _node
            _node.front = self._back
            self._back = _node
        self._size += 1

    def remove_first(self) -> LinkTable:
        _node = self._front
        if self._front is None:
            raise IndexError('链表为空，请添加内容')
        else:
            self._front = self._front.back
            self._front.front = None
            self._size -= 1
        return _node

    def remove_last(self) -> LinkTable:
        _node = self._back
        if self._front is None:
            print("链表是空")
        else:
            self._back = self._back.front
            self._back.back = None
            self._size -= 1
        return _node

    def insert_after(self, node: LinkTable, data: Any) -> None:
        # 我们是要在node之后进行插入，首先要判断node是不是最后一个节点，我们也要保证链表中至少有一个结点
        if self._back == node:
            self.add_back(data)
        else:
            _node = LinkTable(data)
            # _node前面的结点是node，_node后面的应该是node.next
            # 先把_node放在前后之间，再动现有的结点
            _node.back = node.back
            _node.front = node
            # 再让前面的node指向_node    1
            node.back = _node
            # 再让后面的指向_node
            _node.back.front = _node
            self._size += 1

    def insert_before(self, node: LinkTable, data: Any) -> None:
        if self._front == node:
            self.add_front(data)
        else:
            _node = LinkTable(data)
            _node.front = node.front
            _node.back = node
            node.front = _node
            _node.front.back = _node
            self._size += 1

    #普通用户不要用 带有_insert_at
    def insert_at(self, index: int, data: Any) -> None:
        if index < 0 or index > self._size:
                raise IndexError('Index out of range')
        else:
            _node = LinkTable(data)
            if index == 0:
                self.add_front(data)
            elif index == self._size:
                self.add_back(data)
            else:
                p = self._front
                while index > 1:
                    p = p.back
                    index -= 1
                self.insert_after(p, data)

    def remove_at(self, index: int) -> LinkTable:
        if index < 0 or index >= self._size:
            raise IndexError('Index out of range')
        if index == 0:
            return self.remove_first()
        elif index == self._size - 1:
            return self.remove_last()
        else:
            p = self._front
            while index > 0:
                p = p.back
                index -= 1
            p.front.back = p.back
            p.back.front = p.front
            self._size -= 1
            return p

    def contains(self,data:Any):# 判断元素是否存在，存在就返回下标，不存在返回-1
        p = self._front
        i = 0
        while p:
            if p.self == data:
                return i
            i = i + 1
            p = p.back
        else:
            return -1

    def __iter__(self):
        _current = self._front
        while _current:
            yield _current.self
            _current = _current.back