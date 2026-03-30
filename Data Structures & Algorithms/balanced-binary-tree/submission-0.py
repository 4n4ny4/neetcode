# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        isbalanced = True
        def balance(root):
            nonlocal isbalanced
            if not root:
                return 0
            left = balance(root.left)
            right = balance(root.right)
            if abs(left - right) > 1:
                isbalanced = False
                return 0
            else:
                return max(left, right) + 1
        balance(root)
        return isbalanced
            
            