class Node:
    def __init__(self, data):
        self._data = data
        self._left = None
        self._right = None
        self._parent = None

    @property
    def data(self):
        return self._data

    @property
    def left(self):
        return self._left

    @property
    def right(self):
        return self._right

    @property
    def parent(self):
        return self._parent

    @data.setter
    def data(self, data):
        self._data = data

    @left.setter
    def left(self, left):
        self._left = left

    @right.setter
    def right(self, right):
        self._right = right

    @parent.setter
    def parent(self, parent):
        self._parent = parent

    def __str__(self):
        return f'[{self._data}]'










