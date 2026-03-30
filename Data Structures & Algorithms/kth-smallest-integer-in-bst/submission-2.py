# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        arr = []
        def smallest(root):
            if not root:
                return
            smallest(root.right)
            arr.append(root.val)
            smallest(root.left)
        smallest(root)
        for i in arr:
            print(i)
        return arr[-k]

