# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        """
        - reverse both lists
        - add the numbers to get the sum
        - divide by a lower power of 10 each time and add the numbers to the linked list
        """

        prev = None
        curr = l1
        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        l1 = prev

        prev = None
        curr = l2
        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        l2 = prev

        curr = l1
        l1sum = 0
        while curr:
            l1sum = l1sum * 10 + curr.val
            curr = curr.next
        
        curr = l2
        l2sum = 0
        while curr:
            l2sum = l2sum * 10 + curr.val
            curr = curr.next
        
        total = l1sum + l2sum
        if not total:
            return ListNode(0)

        head = newList = ListNode(-1)
        while total:
            value = total % 10
            total //= 10
            newList.next = ListNode(value)
            newList = newList.next
        return head.next

            

        
            

