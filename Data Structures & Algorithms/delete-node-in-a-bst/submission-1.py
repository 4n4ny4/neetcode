# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertNode(self, root, toInsert):
        if not root:
            return toInsert
        elif root.val < toInsert.val:
            root.right = self.insertNode(root.right, toInsert)
        elif root.val > toInsert.val:
            root.left = self.insertNode(root.left, toInsert)
        else:
            return root
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        if not root:
            return root
        if key == root.val:
            right = root.right
            left = root.left
            if not right:
                return left
            elif not left:
                return right
            elif left and right:
                if left.val > right.val:
                    self.insertNode(left, right)
                    return left
                else:
                    self.insertNode(right, left)
                    return right
            else:
                return None
        elif key > root.val:
            root.right = self.deleteNode(root.right, key)
        elif key < root.val:
            root.left = self.deleteNode(root.left, key)
        return root