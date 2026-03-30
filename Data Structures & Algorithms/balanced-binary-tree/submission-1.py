# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        def balancing(root):
            if not root:
                return [True, 0]
            right = balancing(root.right)
            left = balancing(root.left)
            if abs(right[1] - left[1]) > 1:
                return [False, 0]
            else:
                return [True and right[0] and left[0], max(right[1], left[1]) + 1]
        return balancing(root)[0]