import random

from RBNode import RBNode #节点
from Color import Color #颜色
from random import randint

class RBTree:
    def __init__(self):
        self.root = self.NIL = RBNode(data=None, color=Color.BLACK)

    #搜索
    def search(self, p, data):
        # 在红黑树中查找指定键值的节点
        while p != self.NIL and data != p.data:
            if data < p.data:
                p = p.left
            else:
                p = p.right
        return p

    #中序遍历 深度 不递归
    def inorder_walk(self, p=None):
        if p is None:
            p = self.root
        result = []
        def _inorder(x):
            if x != self.NIL:
                _inorder(x.left)
                result.append((x.data, x.color))
                _inorder(x.right)
        _inorder(p)
        return result
    
    #插入
    def insert(self,data):
        # 插入新节点，初始为红色，最后会调用插入修复函数确保红黑树性质
        node = RBNode(data)
        node.left = self.NIL
        node.right = self.NIL
        y = self.NIL
        x = self.root  # x从根开始向左或者右走，y始终是x的父亲
        while x != self.NIL:
            y = x
            if node.data < x.data:
                x = x.left
            else:
                x = x.right
        node.parent = y
        if y == self.NIL:
            self.root = node
        elif node.data < y.data:
            y.left = node
        else:
            y.right = node
        node.color = Color.RED
        # 此时插入基本完成，但是此处的完成指的是数值大小关系的插入完成了，即现在和BST一样了
        self.insert_fixup(node)

    def insert_fixup(self, z):
        # 插入新节点后，如果它的父节点是红色，就会违反红黑树的性质4（红节点不能有红孩子）。
        # insert_fixup的作用是通过变色和旋转，修复红黑性质，让整棵树重新合法。
        # while z.parent.color == RED:
        #     if z.parent 是祖父的左孩子:
        #         y = z的叔叔（祖父的右孩子）
        #         if y是红色:
        #         # Case 1：叔叔是红的 → 上提祖父、父变黑
        #         else:
        #             if z是父的右孩子:
        #             Case 2：z 是“三角形” → 转换成直线（先旋转父）
        #             Case 3：z 是“直线”结构 → 父变黑，祖父变红，旋转祖父
        #     else:
        #         # 上述对称分支（父在右边）
        while z.parent.color == Color.RED:#如果z父亲颜色为红色
            if z.parent == z.parent.parent.left:  # 等待插入的节点是z(默认红色)且z插入在原来树中的左孩子
                y = z.parent.parent.right  # y无论何时是z的叔叔
                if y.color == Color.RED:
                    z.parent.color = y.color = Color.BLACK  # z的父亲，叔叔都变黑(重新着色)
                    z.parent.parent.color = Color.RED  # z的祖父变红
                    z = z.parent.parent  # z上升指向它的祖父
                else:  # z的叔叔是黑色
                    if z == z.parent.right:  # 情况2：此时的z是右孩子
                        z = z.parent
                        self.left_rotate(z)
                    z.parent.color = Color.BLACK
                    z.parent.parent.color = Color.RED
                    self.right_rotate(z.parent.parent)
            else:
                y = z.parent.parent.left
                if y.color == Color.RED:
                    z.parent.color = Color.BLACK
                    y.color = Color.BLACK
                    z.parent.parent.color = Color.RED
                    z = z.parent.parent
                else:
                    if z == z.parent.left:
                        z = z.parent
                        self.right_rotate(z)
                    z.parent.color = Color.BLACK
                    z.parent.parent.color = Color.RED
                    self.left_rotate(z.parent.parent)
        self.root.color = Color.BLACK


    #左旋转 降低树高
    def left_rotate(self, x):
        # 左旋转：当前节点右子节点上升，即将右孩子提上来，当前节点变为其左孩子
        # 左旋转解决右子树“过高”的不平衡
        y = x.right
        x.right = y.left
        if y.left != self.NIL:
            y.left.parent = x
        y.parent = x.parent  # x的父亲成为y的父亲
        if x.parent == self.NIL:  # x是根
            self.root = y
        elif x == x.parent.left:  # 如果x是左孩子
            x.parent.left = y
        else:  # x是右孩子
            x.parent.right = y
        y.left = x
        x.parent = y

    #右旋转 降低树高
    def right_rotate(self, y):
        # 右旋转：当前节点左子节点上升，即将左孩子提上来，当前节点变为其右孩子
        # 解决左子树“过高”的不平衡
        x = y.left#y是根，x是y的左孩子
        y.left = x.right#把x的右孩子和y接上
        if x.right != self.NIL:#x右孩子不是空，把x右孩子父亲给到y
            x.right.parent = y
        x.parent = y.parent#x的父亲等于y的父亲，y的父亲是空的
        if y.parent == self.NIL:#如果y的父亲是空的
            self.root = x#把根让给x，让x变成根
        elif y == y.parent.right:#y是y父亲的右孩子，y父亲也就是x
            y.parent.right = x#y是x的右孩子
        else:
            y.parent.left = x#y父亲的左孩子
        #指针
        x.right = y#x的右孩子是y
        y.parent = x#y的父亲是x

    def transplant(self, u, v):
        # transplant函数几乎只在删除操作中使用，它是红黑树删除过程中必不可少的子树替换工具
        # 将u从它的父节点上摘下来，用v接到原来的位置上。
        # u当前要被替换掉的节点
        # v用来替代u的新子树（也可能是NIL）
        if u.parent == self.NIL:
            self.root = v
        elif u == u.parent.left:  # u是左孩子
            u.parent.left = v
        else:
            u.parent.right = v
        v.parent = u.parent  # v挂好了之后，要指向父亲

    def minimum(self, node):
        # minimum方法在红黑树中主要用于删除操作中的一种特殊情况，尤其是当要删除的节点有两个子节点时
        while node.left != self.NIL:
            node = node.left
        return node

def draw_tree(t):
    import matplotlib.pyplot as plt
    import networkx as nx

    def add_edges(G, node, x=0, y=0, dx=1.0):
        if node == t.NIL:
            return
        label = f"{node.data}"
        G.add_node(label, pos=(x, y), color='red' if node.color == Color.RED else 'black')
        if node.left != t.NIL:
            left_label = f"{node.left.data}"
            G.add_edge(label, left_label)
            add_edges(G, node.left, x - dx, y - 1, dx / 2)
        if node.right != t.NIL:
            right_label = f"{node.right.data}"
            G.add_edge(label, right_label)
            add_edges(G, node.right, x + dx, y - 1, dx / 2)

    G = nx.DiGraph()
    add_edges(G, t.root)
    pos = nx.get_node_attributes(G, 'pos')
    colors = [G.nodes[n]['color'] for n in G.nodes]
    nx.draw(G, pos, with_labels=True, node_color=colors, font_color='white',
            node_size=1600, font_size=10, arrows=False)
    plt.title("Red-Black Tree")
    plt.show()


if __name__ == '__main__':
    tree = RBTree()
    tree_gan = random.randint(1,12)
    for i in range(tree_gan):
        tree.insert(random.randint(1,100))
    # print('GAN:', tree_gan)




    draw_tree(tree)






