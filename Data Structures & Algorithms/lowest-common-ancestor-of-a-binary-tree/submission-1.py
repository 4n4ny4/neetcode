# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        def canReach(root, target):
            if not root:
                return False
            if root.val == target.val:
                return True
            if canReach(root.right, target) or canReach(root.left, target):
                return True
            return False

        lca = None
        def preorder(root):
            nonlocal lca
            if not root:
                return
            if canReach(root, p) and canReach(root, q):
                print(root.val)
                lca = root
            preorder(root.right)
            preorder(root.left)
        preorder(root)
        return lca

