from collections import deque

class Node:
    def __init__(self, key = None, value = None, next = None, prev = None):
        self.value = value
        self.next = next
        self.prev = prev
        self.key = key

class LRUCache:
    def __init__(self, capacity: int):
        self.hashmap = {}
        self.capacity = capacity
        self.size = 0
        #linked list (double)
        self.left = Node()
        self.right = Node()
        self.left.next = self.right
        self.right.prev = self.left

    def insert(self, toInsert):
        prevNode = self.right.prev
        prevNode.next = toInsert
        toInsert.prev = prevNode
        toInsert.next = self.right
        self.right.prev = toInsert

    def remove(self, toRemove):
        prevNode = toRemove.prev
        nextNode = toRemove.next
        prevNode.next = nextNode
        nextNode.prev = prevNode
    
    def get(self, key: int) -> int:
        if key in self.hashmap.keys():
            self.remove(self.hashmap[key])
            self.insert(self.hashmap[key])
            return self.hashmap[key].value
        else:
            return -1

    def put(self, key: int, value: int) -> None:
        
        if key not in self.hashmap.keys():
            if self.size + 1 > self.capacity:
                del self.hashmap[self.left.next.key]
                self.remove(self.left.next)
                self.size -= 1
            self.hashmap[key] = Node(key, value)
            self.insert(self.hashmap[key])
            self.size += 1
        else:
            self.remove(self.hashmap[key])
            self.hashmap[key].value = value
            self.insert(self.hashmap[key])
        
            

