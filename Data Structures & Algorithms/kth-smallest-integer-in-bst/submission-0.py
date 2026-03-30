# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k:int) -> int:
        arr = []
        self.kthSmallestHelper(root, k, arr)
        return arr[k - 1]
    def kthSmallestHelper(self, root: Optional[TreeNode], k: int, arr: [int]) -> int:
        if not root:
            return
        self.kthSmallestHelper(root.left, k, arr)
        arr.append(root.val)
        self.kthSmallestHelper(root.right, k, arr)
