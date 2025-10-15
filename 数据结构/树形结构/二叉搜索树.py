from Node import Node
from 数据结构.Deque import Deque


class BinarySearchTree:
    def __init__(self):
        self._root = None
        self._size = 0

    def inorder(self, x):
        if x: # x不是None就执行下面的三行，否则这个方法结束执行
            self.inorder(x.left)
            print(x.data, end=" ")
            self.inorder(x.right)

    def inorder_two(self):
        def _inorder(p: Node):
            if p:
                _inorder(p.left)
                print(p.data, end=" ")
                _inorder(p.right)
        _inorder(self._root)

    #中序遍历 递归
    def middle_tree_walk(self,x):
            if x:
                self.middle_tree_walk(x.left)
                print(x.data, end=" ")
                self.middle_tree_walk(x.right)

    # 中序遍历 不递归 封装在栈里
    # def middle_tree_walk_deep(self):
        # queue = Queue() # 遇到一个结点，将其左孩子一直压入栈再慢慢弹出来，弹的时候访问它并处理右孩子
        # p = self._root
        # while queue or p:# 只要栈不空或者树不空都继续循环，除非两个都空才结束
        #     while p:# 一直往左/下走，把所有左孩子压栈
        #         queue.push(p)
        #         p = p.left# 深度遍历，一直走到底
        #     p = queue.pop()
        #     print(p.data, end=" ")
        #     p = p.right

        # deque = Deque()
        # p = self._root
        # while deque or p:
        #     while p:
        #         deque.add_front(p)
        #         p = p.left
        #     p = deque.remove_front()
        #     print(p.data, end=" ")
        #     p = p.right

    def inorder_nonrecursive(self):
        # 遇到一个结点，将其左孩子一直压入栈再慢慢弹出来，弹的时候访问它并处理右孩子
        stack = []
        p = self._root
        while stack or p:  # 只要栈不空或者树不空都继续循环，除非两个都空才结束
            while p:  # 一直往左/下走，把所有左孩子压栈
                stack.append(p)
                p = p.left  # 深度遍历，一直走到底
            p = stack.pop()
            print(p.data, end=" ")
            p = p.right

    #前序遍历
    def perorder(self, x):
        if x: # x不是None就执行下面的三行，否则这个方法结束执行
            print(x.data, end=" ")
            self.perorder(x.left)
            self.perorder(x.right)

    def front_tree_walk(self,x):
        if x:
            print(x.data, end=" ")
            self.front_tree_walk(x.left)
            self.front_tree_walk(x.right)

    #后序遍历
    def postordef(self, x):
        if x: # x不是None就执行下面的三行，否则这个方法结束执行
            self.postordef(x.left)
            self.postordef(x.right)
            print(x.data, end=" ")


    def last_tree_walk(self,x):
        if x:
            self.last_tree_walk(x.left)
            self.last_tree_walk(x.right)
            print(x.data, end=" ")

    #查询
    def search(self, data):
        return self._search(self._root, data)

    def _search(self, p, data):
        if p is None or data == p.data:
            return p
        if data < p.data:
            return self._search(p.left, data)
        else:
            return self._search(p.right, data)



    #最小值
    def minimum(self):  # 一直向左走，遇到左侧为空这个就是最小值
        p = self._root
        while p.left:
            p = p.left
        return p

    def maximum(self):  # 一直向右走，遇到右侧为空这个就是最大值
        p = self._root
        while p.right:
            p = p.right
        return p





    #静态方法 最大值
    @staticmethod
    def _maximum(p):  # 一直向右走，遇到右侧为空这个就是最大值
        while p.right:
            p = p.right
        return p

    # 最小值
    @staticmethod
    def _minimum(self):  # 一直向左走，遇到左侧为空这个就是最小值
        p = self._root
        while p.left:
                p = p.left
        return p

    @property
    def root(self):
        return self._root

    @root.setter
    def root(self, value):
        self._root = value

    # 插入
    def insert(self, data):
        z = Node(data)
        y = None
        x = self.root
        while x:  # x用于找到左侧或者右侧一个有空的地方
            y = x
            # y永远是x的父亲，y对x是亦步亦趋的
            if z.data < x.data:
                x = x.left
            else: # 大于或者等于都插入在右侧
                x = x.right
        # 一旦循环完毕x一定是None
        z.parent = y
        # 下面的elif和else用于确定z插入在y的左侧还是右侧
        if y is None: # 这个if只有在tree是完全空的时候执行一次
            self.root = z
        elif z.data < y.data:
            y.left = z
        else:
            y.right = z




    def _transplant(self, u, v):  # 替换子树（将u替换为v）
        if u.parent is None:  # u是根，就让v做根
            self.root = v
        elif u == u.parent.left:  # u是左孩子
            u.parent.left = v  # 就让v顶替u做左孩子
        else:  # 否则就让v顶替u做右孩子
            u.parent.right = v
        if v:  # v非空
            v.parent = u.parent  # u以前的父亲就是v的父亲，让v的父亲箭头指上去

    # 删除
    def delete(self, data):
        z = self._search(self._root,data)
        if z.left is None:
            self._transplant(z, z.right)
        elif z.right is None:
            self._transplant(z, z.left)
        else:
            y = self._minimum(z.right)
            if y.parent != z:
                self._transplant(y, y.right)
                y.right = z.right
                y.right.parent = y
            self._transplant(z, y)
            y.left = z.left
            y.left.parent = y
        







#树
if __name__ == '__main__':
    tree = BinarySearchTree()
    # tree.insert(2)
    # tree.insert(1)
    # n7 = Node(7)
    # n8 = Node(8)
    # n9 = Node(9)
    # n6 = Node(6)
    # n5 = Node(5)
    # n3 = Node(3)
    # n4 = Node(4)
    #
    #
    # #树杈
    # n7.left = n5
    # n7.right = n9
    # n9.left = n8
    # n5.left = n3
    # n5.right = n6
    # n3.right = n4
    #
    #
    # #根是7
    # tree.root = n7


    # tree.middle_tree_walk(tree.root)
    # print()
    # tree.perorder(tree.root)
    # print()
    # tree.postordef(tree.root)
    # print()
    # print(tree.search(tree.root, 3))
    # tree.inorder_two()

if __name__ == '__main__':
    bst = BinarySearchTree()
    bst.insert(7)
    bst.insert(5)
    bst.insert(9)
    bst.insert(3)
    bst.insert(6)
    bst.insert(8)
    bst.insert(4)
    # bst.delete(bst.minimum())
    # bst.delete(bst.maximum())
    # bst.middle_tree_walk_deep()
    bst.inorder_nonrecursive()
    print()
    bst.inorder_two()





















