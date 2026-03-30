# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        return self.reverseListHelper(head, None)
        
            
       

        
    def reverseListHelper(self, head:Optional[ListNode], prev: Optional[ListNode]):
        if not head:
            return prev
        temp = head.next
        head.next = prev
        prev = head
        head = temp
        return self.reverseListHelper(head, prev)

        

