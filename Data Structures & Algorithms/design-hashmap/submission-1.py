class TreeNode:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.left = None
        self.right = None

class BST:
    def __init__(self, key, value):
        if key!=None and value!=None:
            self.root = TreeNode(key, value)
        else:
            self.root = None
    def insert(self, root, key, val):
        if not root:
            return TreeNode(key, val)
        if root.key > key:
            root.left = self.insert(root.left, key, val)
        if root.key < key:
            root.right = self.insert(root.right, key, val)
        if root.key == key:
            root.value = val
            return root
        return root
    
    def delete(self, root, key):
        if root.key > key:
            root.left = self.delete(root.left, key)
        elif root.key < key:
            root.right = self.delete(root.right, key)
        else:
            if not root.left:
                return root.right
            if not root.right:
                return root.left
            else:
                toreplace = root.right
                while toreplace.left:
                    toreplace = toreplace.left
                root.key = toreplace.key
                root.value = toreplace.value
                root.right = self.delete(root.right, toreplace.key)
        return root
    
    def put(self, key, value):
        self.root = self.insert(self.root, key, value)
    
    def remove(self, key):
        if self.root:
            self.root = self.delete(self.root, key)
    
    def search(self, root, key):
        if not root:
            return -1
        if root.key == key:
            return root.value
        if root.key > key:
            return self.search(root.left, key)
        if root.key < key:
            return self.search(root.right, key)
        return -1 

    def get(self, key):
        return self.search(self.root, key)

    
class MyHashMap:

    def __init__(self):
        self.SIZE = 10000
        self.hashmap = [BST(None, None) for _ in range(self.SIZE)]

    def put(self, key: int, value: int) -> None:
        self.hashmap[key%self.SIZE].put(key, value)

    def get(self, key: int) -> int:
        return self.hashmap[key%self.SIZE].get(key)
        

    def remove(self, key: int) -> None:
        self.hashmap[key%self.SIZE].remove(key)
        


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)