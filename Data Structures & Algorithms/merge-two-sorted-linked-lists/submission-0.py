# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if list1 == None:
            return list2
        if list2 == None:
            return list1
        head = ListNode()
        curr = head
        curr1 = list1
        curr2 = list2
        while(curr1 != None and curr2 != None):
            if(curr1.val > curr2.val):
                curr.next = curr2
                curr2 = curr2.next
            else:
                curr.next = curr1
                curr1 = curr1.next
            curr = curr.next
        if(curr1):
            curr.next = curr1
        if (curr2):
            curr.next = curr2
        return head.next
