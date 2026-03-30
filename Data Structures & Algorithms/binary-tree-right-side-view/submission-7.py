# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque
class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        arr = []
        q = deque()
        curr = root
        q.append(curr)
        while q:
            length = len(q)
            for i in range(length):
                curr = q.popleft()
                if curr:
                    if i == length - 1:
                        arr += [curr.val]
                    if curr.left:
                        q.append(curr.left)
                    if curr.right:
                        q.append(curr.right)
        return arr


            