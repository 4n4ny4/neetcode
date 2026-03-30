# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        """
        idea is to find when p.val <= root.val and q.val >= root.val
        else check which side both are on and traverse to that side

        """
        print(root.val)
        if (p.val <= root.val <= q.val) or (p.val >= root.val >= q.val):
            return root
        elif p.val > root.val:
            root = self.lowestCommonAncestor(root.right, p, q)
        elif p.val < root.val:
            root = self.lowestCommonAncestor(root.left, p, q)
        return root

