from enum import Enum
# 当我们要创建一个类型，这个类型就只有几个固定值的时候都建议用枚举
# 枚举
class Color(Enum):  # Python中的枚举是一个类，自己写一个类继承它就可以了
    RED = 0
    BLACK = 1