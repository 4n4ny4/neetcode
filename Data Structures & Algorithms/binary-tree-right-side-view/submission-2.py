# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque
class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
       
        if not root:
            return []
        else:
            queue = deque()
            queue.append(root)
            rightList = []
            while queue:
                levelSize = len(queue)
                for i in range(levelSize):
                    curr = queue.popleft()
                    if i == levelSize - 1:
                        rightList.append(curr.val)
                    if curr.left:
                        queue.append(curr.left)
                    if curr.right:
                        queue.append(curr.right)
            return rightList

            