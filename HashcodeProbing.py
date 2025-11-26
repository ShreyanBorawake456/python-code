class HashTable:
    def __init__(self,size):
        self.size = size
        self.table = [None] * size

    def hash_func(self,key):
        return key % self.size

    def insert(self,key,value):
        index = self.hash_func(key)
        while self.table[index] is not None:
            index = (index + 1) % self.size
            self.table[index] = (key,value)

    def display(self):
        for i in range(self.size):
            print(i,":",self.table[i])

ht = HashTable(5)

ht.insert(1,"A")
ht.insert(6,"B")
ht.insert(11,"C")
ht.insert(3,"D")

ht.display()

