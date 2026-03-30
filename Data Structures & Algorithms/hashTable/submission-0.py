class Pair:
    def __init__(self, key = None, value=None):
        self.key = key
        self.value = value
class HashTable:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.size = 0
        self.hashmap = [None] * self.capacity
    def _hash(self, key: int) -> int:
        return key % self.capacity
    def insert(self, key: int, value: int) -> None:
        hashedKey = self._hash(key)
        while self.hashmap[hashedKey] != None and self.hashmap[hashedKey].key != key:
            hashedKey = (hashedKey + 1) % self.capacity
        if self.hashmap[hashedKey] == None:
            self.size += 1
            self.hashmap[hashedKey] = Pair(key, value)
            if self.size / self.capacity >= 0.5:
                self.resize()
        else:
            self.hashmap[hashedKey] = Pair(key, value)
            

    def get(self, key: int) -> int:
        hashedKey = self._hash(key)
        while self.hashmap[hashedKey] != None and self.hashmap[hashedKey].key != key:
            hashedKey = (hashedKey + 1) % self.capacity
        if self.hashmap[hashedKey]:
            return self.hashmap[hashedKey].value
        else:
            return -1


    def remove(self, key: int) -> bool:
        hashedKey = self._hash(key)
        while self.hashmap[hashedKey] != None and self.hashmap[hashedKey].key != key:
            hashedKey = (hashedKey + 1) % self.capacity
        if self.hashmap[hashedKey]:
            self.hashmap[hashedKey] = None
            self.size -= 1
            hashedKey = (hashedKey + 1) % self.capacity
        else:
            return False
        while self.hashmap[hashedKey] != None:
            pair = self.hashmap[hashedKey]
            self.hashmap[hashedKey] = None
            self.size -= 1
            self.insert(pair.key, pair.value)
            hashedKey = (hashedKey + 1) % self.capacity
        return True

    def getSize(self) -> int:
        return self.size


    def getCapacity(self) -> int:
        return self.capacity


    def resize(self) -> None:
        self.capacity *= 2
        self.size = 0
        oldmap = self.hashmap
        self.hashmap = [None] * self.capacity
        for pair in oldmap:
            if pair:
                self.insert(pair.key, pair.value)
        


