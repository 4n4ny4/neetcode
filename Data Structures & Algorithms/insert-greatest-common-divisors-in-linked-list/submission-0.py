# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def insert(self, prev, nxt, node):
        prev.next = node
        node.next = nxt
    
    def gcd(self, val1, val2):
        minNum = min(val1, val2)
        for i in range(minNum, 0, -1):
            if val1 % i == 0 and val2% i == 0:
                return i

    def insertGreatestCommonDivisors(self, head: Optional[ListNode]) -> Optional[ListNode]:
        curr = head
        while curr.next:
            prev = curr
            nxt = curr.next
            node = ListNode(self.gcd(prev.val, nxt.val))
            self.insert(prev, nxt, node)
            curr = nxt
        return head
            
