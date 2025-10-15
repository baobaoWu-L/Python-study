class WaterBottle:
    SMALL = 350
    MEDIUM = 500
    LARGE = 750  # （单位：毫升）
    DEFAULT_BRAND = "Aqua"
    CREATED_COUNT = 0
    def __init__(self, capacity_ml=0, current_ml=0, brand=None):
        WaterBottle.CREATED_COUNT += 1
        if capacity_ml < 0 or current_ml < 0:
            self.capacity_ml = self.current_ml = 0
        elif current_ml > capacity_ml:
            self.current_ml  = self.capacity_ml = capacity_ml
        else:
            self.capacity_ml = capacity_ml
            self.current_ml = current_ml
        if brand != '' and brand is not None:
            self.brand = brand
        else:
            self.brand = WaterBottle.DEFAULT_BRAND

    def __str__(self):
        return f"{self.brand} 水壶：{self.current_ml}/{self.capacity_ml} ml"



    def drink(self, amount_ml):
        if amount_ml <= self.current_ml:
            self.current_ml -= amount_ml
            return amount_ml
        else:
            drink1 = self.current_ml
            self.current_ml = 0
            return drink1

    def refill(self, amount_ml=None):
        drink1 = self.capacity_ml - self.current_ml
        if amount_ml is  None:
            self.capacity_ml = self.current_ml
            return amount_ml
        else:
            self.current_ml = self.capacity_ml
            return drink1

    @classmethod
    def set_default_brand(cls, brand):
        cls.DEFAULT_BRAND = brand
        return brand
    @classmethod
    def small(cls):
        return WaterBottle(capacity_ml=cls.SMALL, brand=cls.DEFAULT_BRAND)
    @classmethod
    def large(cls,brand):
        if brand == '' and brand is  None:
            return WaterBottle(capacity_ml=cls.LARGE,brand=cls.DEFAULT_BRAND)
        else:
            return WaterBottle(capacity_ml=cls.LARGE, brand=brand)
    @classmethod
    def created_count(cls):
        return cls.CREATED_COUNT
    @classmethod
    def stars(cls):
        print(f'已创建了{cls.CREATED_COUNT} 个水壶')







w = WaterBottle(100, 100, 'lll')
w1 = WaterBottle(100, 100, 'Lovebreaker')
w2 = WaterBottle(100, 100, 'qiijing')
print(w)
print(w1)
print(w2)
print(f'我想喝200，实际喝到的是{w.drink(200)}')
print(f'我想灌200，实际灌了{w.refill(200)}')
WaterBottle.stars()
