class ListNode:
    def __init__(self, value, next=None, prev = None):
        self.value = value
        self.next = next
        self.prev = prev



class MyCircularQueue:

    def __init__(self, k: int):
        self.size = 0
        self.k = k
        self.head = ListNode(-1)
        self.tail = ListNode(-1)
        self.head.next = self.tail
        self.tail.prev = self.head

    def enQueue(self, value: int) -> bool:
        if self.size < self.k:
            toInsert = ListNode(value)

            prev = self.tail.prev
            prev.next = toInsert
            toInsert.prev = prev
            toInsert.next = self.tail
            self.tail.prev = toInsert
            self.size += 1
            return True
        return False


    def deQueue(self) -> bool:
        if self.size > 0:
            toRemove = self.head.next
            nxt = toRemove.next
            self.head.next = nxt
            nxt.prev = self.head
            self.size -= 1
            return True
        return False

    def Front(self) -> int:
        if self.size > 0:
            return self.head.next.value
        return -1
        

    def Rear(self) -> int:
        if self.size > 0:
            return self.tail.prev.value
        return -1
        
    def isEmpty(self) -> bool:
        return self.size == 0

    def isFull(self) -> bool:
        return self.size == self.k
        


# Your MyCircularQueue object will be instantiated and called as such:
# obj = MyCircularQueue(k)
# param_1 = obj.enQueue(value)
# param_2 = obj.deQueue()
# param_3 = obj.Front()
# param_4 = obj.Rear()
# param_5 = obj.isEmpty()
# param_6 = obj.isFull()