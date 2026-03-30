class ListNode:
    def __init__(self, key, val, nxt = None, prev = None):
        self.val = val
        self.nxt = nxt
        self.prev = prev
        self.key = key

class LRUCache:
    """
    get - return value corresponding to key if exists
    put - update value of key if key exists; if exists cap, remove Least recent used key
    - using a linked list + pointer manipulation to move to a diff position
    - use a hashmap to check if the key exists
    - so we could use a hashmap which points to nodes that form a linked list
    """
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.size = 0
        self.hashmap = {}
        self.head = ListNode(-1, -1)
        self.tail = ListNode(-1, -1)
        self.head.nxt = self.tail
        self.tail.prev = self.head

    def moveToLast(self, node):
        prev = self.tail.prev
        prev.nxt = node
        node.nxt = self.tail
        node.prev = prev
        self.tail.prev = node
    
    def connect(self, node):
        prev = node.prev
        nxt = node.nxt
        prev.nxt = nxt
        nxt.prev = prev

    def remove(self, node):
        prev = node.prev
        nxt = node.nxt
        prev.nxt = nxt
        nxt.prev = prev

    def get(self, key: int) -> int:
        if key not in self.hashmap:
            return -1
        else:
            node = self.hashmap[key]
            print(node.val, node.prev.val, node.nxt.val)
            self.connect(node)
            self.moveToLast(node)
            return self.hashmap[key].val

    def put(self, key: int, value: int) -> None:
        if key in self.hashmap:
            self.hashmap[key].val = value
            self.connect(self.hashmap[key])
            self.moveToLast(self.hashmap[key])
        elif self.size + 1 > self.capacity:
            del self.hashmap[self.head.nxt.key]
            self.remove(self.head.nxt)
            node = ListNode(key, value)
            self.hashmap[key] = node
            self.moveToLast(node)
        else:
            node = ListNode(key, value)
            self.hashmap[key] = node
            self.moveToLast(node)
            self.size += 1

            

        
