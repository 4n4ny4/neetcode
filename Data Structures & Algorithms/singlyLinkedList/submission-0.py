class ListNode:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next

class LinkedList:
    
    def __init__(self):
        self.head = ListNode(-1)
    
    def get(self, index: int) -> int:
        curr = self.head.next
        idx = 0
        while curr and idx < index:
            curr = curr.next
            idx += 1
        return curr.val if curr else -1

    def insertHead(self, val: int) -> None:
        next = self.head.next
        self.head.next = ListNode(val)
        self.head.next.next = next
        print(self.getValues())

    def insertTail(self, val: int) -> None:
        curr = self.head
        while curr.next:
            curr = curr.next
        curr.next = ListNode(val)

    def remove(self, index: int) -> bool:
        curr = self.head
        idx = 0
        while curr and idx != index:
            curr = curr.next
            idx += 1
        if not curr or not curr.next:
            return False
        next = curr.next.next
        curr.next = next
        print(self.getValues())
        return True


    def getValues(self) -> List[int]:
        res = []
        curr = self.head.next
        while curr:
            res.append(curr.val)
            curr = curr.next
        return res
        
        
