class ListNode:
    def __init__(self, value=-1, prev=None, next=None):
        self.val = value
        self.prev = prev
        self.next = next
class Deque:
    
    def __init__(self):
        self.head = ListNode(-1)
        self.tail = ListNode(-1)
        self.head.next = self.tail
        self.tail.prev = self.head

    def isEmpty(self) -> bool:
        return self.head.next == self.tail
        

    def append(self, value: int) -> None:
        toInsert = ListNode(value)
        prev = self.tail.prev
        toInsert.next = self.tail
        toInsert.prev = prev
        self.tail.prev = toInsert
        prev.next = toInsert
        

    def appendleft(self, value: int) -> None:
        toInsert = ListNode(value)
        nxt = self.head.next
        self.head.next = toInsert
        nxt.prev = toInsert
        toInsert.next = nxt
        toInsert.prev = self.head
        
    def pop(self) -> int:
        if self.isEmpty():
            return -1
        prev = self.tail.prev.prev
        toPop = self.tail.prev.val
        prev.next = self.tail
        self.tail.prev = prev
        return toPop

    
    def popleft(self) -> int:
        if self.isEmpty():
            return -1
        nxt = self.head.next.next
        toPop = self.head.next.val
        self.head.next = nxt
        nxt.prev = self.head
        return toPop


        
