# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSameTree(self, root, subRoot):
        if not root and not subRoot:
            return True
        elif root and not subRoot:
            return False
        if not root and subRoot:
            return False
        if root.val != subRoot.val:
            return False
        return self.isSameTree(root.left, subRoot.left) and self.isSameTree(root.right, subRoot.right)

    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        stack = [(root, subRoot)]
        res = False
        while stack:
            root, subRoot = stack.pop()
            if not root or not subRoot:
                continue
            elif root.val == subRoot.val:
                res = res or self.isSameTree(root, subRoot)
            stack.append((root.right, subRoot))
            stack.append((root.left, subRoot))
        return res
                
        
        
                    