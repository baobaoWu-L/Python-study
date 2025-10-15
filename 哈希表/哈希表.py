class HashTable:
    def __init__(self, size=10):
        self.size = size
        self.table = [[] for _ in range(size)]  # 每个槽是一个链表

    def hash_func(self, key):
        return hash(key) % self.size

    def insert(self, key, value):
        index = self.hash_func(key)
        # 如果 key 已存在，更新 value
        for i, (k, v) in enumerate(self.table[index]):
            if k == key:
                self.table[index][i] = (key, value)
                return
        # 否则插入新键值对
        self.table[index].append((key, value))

    def search(self, key):
        index = self.hash_func(key)
        for k, v in self.table[index]:
            if k == key:
                return v
        return None  # 没找到

    def delete(self, key):
        index = self.hash_func(key)
        for i, (k, v) in enumerate(self.table[index]):
            if k == key:
                del self.table[index][i]
                return True
        return False

    def __repr__(self):
        return str(self.table)


# 使用示例
ht = HashTable(size=5)
ht.insert("banana", 20)
ht.insert("banana", 10)
ht.insert("orange", 30)
print("查找 apple:", ht.search("apple"))
ht.delete("banana")
print("哈希表内容:", ht)