# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        length = 0
        curr = head
        while curr:
            curr = curr.next
            length += 1
        
        index = length - n - 1
        if index == -1:
            head = head.next
            return head
        
        length = 0
        curr = head
        while length != index:
            curr = curr.next
            length += 1
        
        next = curr.next.next if curr and curr.next else None
        if curr:
            curr.next = next
        return head
