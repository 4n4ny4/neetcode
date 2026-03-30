# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        stack = [[root]]
        res = [[root.val]] if root else []
        while stack != [[]]:
            nodes = stack.pop()
            batch = []
            values = []
            for node in nodes:
                if not node:
                    continue
                if node.left:
                    batch.append(node.left)
                    values.append(node.left.val)
                if node.right:
                    batch.append(node.right)
                    values.append(node.right.val)
            if values:
                res.append(values)
            stack.append(batch)
        return res

