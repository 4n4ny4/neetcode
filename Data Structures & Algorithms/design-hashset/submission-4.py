class ListNode:
    def __init__(self, val):
        self.val = val
        self.next = None
        self.prev = None

class MyHashSet:

    def __init__(self):
        self.hashset = [ListNode(-1) for _ in range(10000)]

    def add(self, key: int) -> None:
        curr = self.hashset[key%10000]
        while curr.next:
            if curr.next.val == key:
                return
            curr = curr.next
        curr.next = ListNode(key)
        prev = curr
        curr = curr.next
        curr.prev = prev

    def remove(self, key: int) -> None:
        curr = self.hashset[key%10000]
        while curr:
            if curr.val == key:
                curr.prev.next = curr.next
                if curr.next:
                    curr.next.prev = curr.prev
            curr = curr.next
        
    def contains(self, key: int) -> bool:
        curr = self.hashset[key%10000]
        while curr:
            if curr.val == key:
                return True
            curr = curr.next
        return False


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)