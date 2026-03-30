class ListNode:
    def __init__(self, key, value, next = None, prev = None):
        self.value = value
        self.next = next
        self.prev = prev
        self.key = key

class List:
    def __init__(self):
        self.head = ListNode(-1, -1)
        self.tail = ListNode(-1, -1)
        self.head.next = self.tail
        self.tail.prev = self.head
    
    def remove(self, node):
        nxt = node.next
        prev = node.prev
        prev.next = nxt
        nxt.prev = prev
    
    def add(self, key, value):
        toInsert = ListNode(key, value)
        prev = self.tail.prev
        prev.next = toInsert
        toInsert.prev = prev
        toInsert.next = self.tail
        self.tail.prev = toInsert
        return toInsert



class LRUCache:

    def __init__(self, capacity: int):
        self.hashmap = {}
        self.size = 0
        self.linkedList = List()
        self.capacity = capacity

        
        

    def get(self, key: int) -> int:
        if key in self.hashmap:
            val = self.hashmap[key].value
            self.linkedList.remove(self.hashmap[key])
            self.hashmap[key] = self.linkedList.add(key, val)
            return val
        return -1


        

    def put(self, key: int, value: int) -> None:
        if self.size < self.capacity:
            if key in self.hashmap:
                self.linkedList.remove(self.hashmap[key])
                self.hashmap[key] = self.linkedList.add(key, value)
            else:
                self.hashmap[key] = self.linkedList.add(key, value)
                self.size += 1
        else:
            if key in self.hashmap:
                self.linkedList.remove(self.hashmap[key])
                self.hashmap[key] = self.linkedList.add(key, value)
            else:
                toPopKey = self.linkedList.head.next.key
                self.linkedList.remove(self.linkedList.head.next)
                self.hashmap.pop(toPopKey)
                self.hashmap[key] = self.linkedList.add(key, value)
        
