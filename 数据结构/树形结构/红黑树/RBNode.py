from Color import Color
class RBNode:
    def __init__(self, data, color=Color.RED, left=None, right=None, parent=None):
        self.data = data
        self.color = color
        self.left = left
        self.right = right
        self.parent = parent
        """
        为什么我们默认插入红色节点？
        1. 更容易维护红黑树的特性，比如性质5
        从任一节点到其所有后代叶子节点的简单路径都包含相同数量的黑色节点
        我们插入红色只需要insert_fixup，如果插入黑色可能就会破坏
        2. 红色节点不会增加黑高（black-height）。所以插入红色节点不会立即破坏路径黑节点计数，而插入黑色节点则可能导致路径黑节点不一致。
        3. 红色更“弱”，更灵活调整：如果插入冲突，红色可以变黑（颜色翻转或旋转），而黑色插入后如果需要“拔掉”就更麻烦。
        """