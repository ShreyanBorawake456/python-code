class HashTable:
    def __init__(self,size):
        self.size = size
        self.table = [[] for _ in range(size)]

    def hash_func(self,key): 
        return key % self.size

    def insert(self,key,value):
        index = self.hash_func(key)
        self.table [index].append((key,value))

    def display(self):
        for i in range(self.size):
            print(i,":",self.table[i])


ht = HashTable(5)

ht.insert(1,"a")
ht.insert(6,"b")
ht.insert(11,"c")
ht.insert(3,"d")

ht.display()
