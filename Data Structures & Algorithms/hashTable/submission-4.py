class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.next = None
class HashTable:
    
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.ht = [None for _ in range(self.capacity)]
        self.size = 0
        

    def insert(self, key: int, value: int) -> None:
        idx = self.getIndex(key)
        curr = self.ht[idx]
        if not curr:
            self.ht[idx] = Node(key, value)
            self.size += 1
            if self.size * 2 >= self.capacity:
                self.resize()
        else:
            while curr and curr.key != key:
                if curr.next:
                    curr = curr.next
                else:
                    break
            if curr.key == key:
                curr.value = value
                return
            curr.next = Node(key, value)
            self.size += 1
            if self.size * 2 >= self.capacity:
                self.resize()

    def getIndex(self, key):
        return key % self.capacity

    def get(self, key: int) -> int:
        idx = self.getIndex(key)
        curr = self.ht[idx]
        while curr and curr.key != key:
            curr = curr.next
        return curr.value if curr else -1
    
    def remove(self, key: int) -> bool:
        idx = self.getIndex(key)
        curr = self.ht[idx]
        while curr and curr.key != key:
            if curr.next and curr.next.key == key:
                break
            curr = curr.next
        if not curr:
            return False
        if curr.key == key:
            self.ht[idx] = None
            self.size -= 1
            return True
        nxt = curr.next.next if curr.next else None
        curr.next = nxt
        self.size -= 1
        return True

    def getSize(self) -> int:
        return self.size


    def getCapacity(self) -> int:
        return self.capacity

    def resize(self) -> None:
        for i in range(self.capacity):
            self.ht.append(None)
        self.capacity *= 2


