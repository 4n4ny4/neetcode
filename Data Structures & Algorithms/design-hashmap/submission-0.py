class ListNode:

    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.next = None
        self.prev = None

class MyHashMap:
    def __init__(self):
        self.buckets = [ListNode(-1,-1) for _ in range(10000)]

    def put(self, key: int, value: int) -> None:
        curr = self.buckets[key % 10000]
        while curr.next:
            if curr.next.key == key:
                curr.next.val = value
                return
            curr = curr.next
        newNode = ListNode(key, value)
        curr.next = newNode
        newNode.prev = curr
        

    def get(self, key: int) -> int:
        curr = self.buckets[key % 10000]
        while curr.next:
            if curr.next.key == key:
                return curr.next.val
            curr = curr.next
        return -1
        
    def remove(self, key: int) -> None:
        curr = self.buckets[key%10000]
        while curr:
            if curr.key == key:
                if curr.prev:
                    curr.prev.next = curr.next
                if curr.next:
                    curr.next.prev = curr.prev
                return
            curr = curr.next
        


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)