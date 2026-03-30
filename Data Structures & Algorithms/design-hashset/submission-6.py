class TreeNode:
    def __init__(self, val):
        self.right = None
        self.left = None
        self.val = val
class BST:
    def __init__(self, root):
        self.root = root
    
    def insert(self, root, val):
        if not root:
             return TreeNode(val)
        if root.val == val:
            return root
        elif root.val > val:
            root.left = self.insert(root.left, val)
        elif root.val < val:
            root.right = self.insert(root.right, val)
        return root
    
    def delete(self, root, val):
        if not root:
            return 
        if root.val < val:
            root.left = self.delete(root.left, val)
        if root.val > val:
            root.right = self.delete(root.right, val)
        else:
            if not root.right:
                return root.left
            if not root.left:
                return root.right
            toreplace = root.right
            while toreplace.left:
                toreplace = toreplace.left
            root.val = toreplace.val
            root.right = self.delete(root.right, toreplace.val)
        return root
    
    def search(self, root, key):
        if not root:
            return False
        if root.val == key:
            return True
        if root.val > key:
            res = self.search(root.left, key)
        if root.val < key:
            res = self.search(root.right, key)
        return res
    
    def add(self, key):
        self.root = self.insert(self.root, key)
    
    def remove(self, key):
        self.root = self.delete(self.root, key)
    
    def contains(self, key):
        return self.search(self.root, key)


class MyHashSet:

    def __init__(self):
        self.hashset = [BST(None) for _ in range(10000)]

    def add(self, key: int) -> None:
        self.hashset[key%10000].add(key) 

    def remove(self, key: int) -> None:
        self.hashset[key%10000].remove(key)

    def contains(self, key: int) -> bool:
        return self.hashset[key%10000].contains(key)


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)