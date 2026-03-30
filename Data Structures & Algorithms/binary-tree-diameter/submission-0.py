# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        diam = 0
        def findDiam(root):
            nonlocal diam
            if not root:
                return 0
            left = findDiam(root.left)
            right = findDiam(root.right)
            diam = max(left + right, diam)
            return 1 + max(left, right)
        findDiam(root)
        return diam
        
