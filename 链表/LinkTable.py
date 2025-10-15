from typing import Any, Optional

# 类里面所有的变量/属性/字段/成员变量/数据成员都应该保护起来，用_或者__
# 然后根据实际需要添加@property或者@属性.setter
# Optional[类型]表示前面的变量要么是None要么是“类型”
# Any表示前面的变量是什么类型都可以
class LinkTable:
    def __init__(self,data:Any):
        self._front : Optional[LinkTable] = None# 前一个元素的引用
        self._self : Any = data# 当前元素内容
        self._back : Optional[LinkTable] = None# 后一个元素的引用

    @property
    def front(self) -> Optional['LinkTable']:
        return self._front

    @property
    def back(self) -> Optional['LinkTable']:
        return self._back

    @property
    def self(self) -> any:
        return self._self

    @self.setter#修改自身属性
    def self(self,value:any) -> None:
        self._self = value

    @front.setter#修改前一个属性
    def front(self,value:Optional['LinkTable']) -> None:
        self._front = value

    @back.setter#修改后一个属性
    def back(self,value:Optional['LinkTable']) -> None:
        self._back = value






