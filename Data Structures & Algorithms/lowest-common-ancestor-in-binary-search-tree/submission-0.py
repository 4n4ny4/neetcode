# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        # find path to p and q
        def findPath(root, target):
            stack = [(root, [root])]
            while stack:
                node, path = stack.pop()
                if node.val == target.val:
                    return path
                if node.left:
                    stack.append((node.left, path + [node.left]))
                if node.right:
                    stack.append((node.right, path + [node.right]))
        path_p = findPath(root, p)
        path_q = findPath(root, q)
        i, j = 0, 0
        idx = 0
        while i < len(path_p) and j < len(path_q) and path_p[i] == path_q[j]:
            idx += 1
            i += 1
            j += 1
        return path_p[idx - 1]
    
            
            

                
