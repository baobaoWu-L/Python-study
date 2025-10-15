# /*
#                    _ooOoo_
#                   o8888888o
#                   88" . "88
#                   (| -_- |)
#                   O\  =  /O
#                ____/`---'\____
#              .'  \\|     |//  `.
#             /  \\|||  :  |||//  \
#            /  _||||| -:- |||||-  \
#            |   | \\\  -  /// |   |
#            | \_|  ''\---/''  |   |
#            \  .-\__  `-`  ___/-. /
#          ___`. .'  /--.--\  `. . __
#       ."" '<  `.___\_<|>_/___.'  >'"".
#      | | :  `- \`.;`\ _ /`;.`/ - ` : | |
#      \  \ `-.   \_ __\ /__ _/   .-` /  /
# ======`-.____`-.___\_____/___.-`____.-'======
#                    `=---='
# ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
#             佛祖保佑       永无BUG
# */
class Elevator:
    MIN_FLOOR = 1
    DEFAULT_MAX_FLOOR = 18
    DEFAULT_CAPACITY = 8
    DEFAULT_BRAND = "LiftCo"
    created_count = 0

    def __init__(self, max_floor=None, capacity=None, brand=None, current_floor=None, occupancy=None):
        Elevator.created_count += 1
        self.trips = 0
        if max_floor is None or max_floor < Elevator.MIN_FLOOR:  # max_floor是电梯最高楼层
            self.max_floor = Elevator.DEFAULT_MAX_FLOOR
        else:
            self.max_floor = max_floor

        if capacity < 0:
            self.capacity = Elevator.DEFAULT_CAPACITY
        else:
            self.capacity = capacity

        if current_floor < Elevator.MIN_FLOOR:
            self.current_floor = Elevator.MIN_FLOOR
        elif current_floor > self.max_floor:
            self.current_floor = self.max_floor
        else:
            self.current_floor = current_floor

        if occupancy < 0:
            self.occupancy = 0
        elif occupancy > self.capacity:
            self.occupancy = self.capacity
        else:
            self.occupancy = occupancy

        if brand is not None and brand != '':
            self.brand = brand
        else:
            self.brand = self.DEFAULT_BRAND

    def __str__(self):
        return f'{self.brand}电梯:{self.current_floor}/{self.max_floor}层，乘客:{self.occupancy}/{self.capacity}'


    def move_to(self, floor):  # 这个方法就是进电梯按楼层，想去几楼floor就是几
            # 先看我在几楼，调用下面的up或者down去几楼
        # if  floor == self.current_floor:
        #     return self.current_floor
        # elif floor != self.current_floor:
        #     self.current_floor = floor
        #     return floor
        # elif floor > self.max_floor:
        #     self.max_floor = floor
        # return self.max_floor


        # if floor == self.current_floor:
        #     return self.current_floor
        # elif floor != self.current_floor:
        #     self.current_floor = floor
        #     return floor
        # elif floor > self.max_floor:
        #     self.max_floor = floor
        #     return self.max_floor
        # elif floor < self.current_floor:
        #     self.current_floor = floor
        #     return floor


        # if self.current_floor > floor:
        #     self.current_floor = self.max_floor
        # elif self.current_floor < floor:
        #     self.current_floor = floor
        # return self

        if Elevator.MIN_FLOOR <= floor <= self.max_floor:
            if floor > self.current_floor:
                self.current_floor = e1.up(floor)
            elif floor < self.max_floor:
                self.max_floor = e1.down(floor)
        return floor




    def up(self, n=0):
        if n > 0:
            self.current_floor += n
            self.trips += 1
        return self.current_floor


    def down(self, n=0):
        if n > 0:
            self.current_floor -= n
            self.trips += 1
        return self.current_floor

    def board(self, n=0):
        if n > self.capacity:
            return  self.capacity
        else:
            return self.occupancy + n

    def alight(self, n=0):
        if n > self.capacity:
            return self.capacity
        else:
            return self.occupancy - n









    def empty(self):
        self.occupancy = 0
        return self.occupancy
    def is_empty(self):
        return self.occupancy == 0
    @classmethod
    def set_default_brand(cls, brand):
        cls.DEFAULT_BRAND = brand
        return brand
    @classmethod
    def compact(cls):
        return Elevator(capacity=4,brand=cls.DEFAULT_BRAND,max_floor=cls.DEFAULT_MAX_FLOOR,occupancy=cls.DEFAULT_CAPACITY)

    @classmethod
    def high_capacity(cls, brand=None):
        if brand == '' and brand is None:
            return Elevator(capacity=16, brand=cls.DEFAULT_BRAND)
        else:
            return Elevator(capacity=16, brand=brand)

    @classmethod
    def stats(cls):
        return Elevator.created_count





e1 = Elevator(30, 16, 'xxx', 1, 5)
print(e1)
e2 = Elevator(3, 4, 'xxx', 10, 5)
# 我设计的电梯最多3楼坐4个人，但是现在我让电梯停留在10楼坐5个人
print(e2)
print(f'{e1},向上到达了{e1.up(19)}层,又下降到了{e1.down(4)}层,中途上来了4人，一共{e1.board(4)}人,在一层下去了{e1.alight(20)}人')
print(f'已创建了{Elevator.created_count}部电梯')
