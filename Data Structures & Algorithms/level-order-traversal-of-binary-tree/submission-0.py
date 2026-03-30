# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        queue = deque()
        treeList = []
        queue.append(root)
        levelNum = 0
        while queue:
            levelList = []
            levelSize = len(queue)
            for _ in range(levelSize):
                curr = queue.popleft()
                levelList.append(curr.val)
                if curr.left:
                    queue.append(curr.left)
                if curr.right:
                    queue.append(curr.right)
            levelNum += 1
            treeList.append(levelList)
        print(levelNum)
        return treeList
            
                



        