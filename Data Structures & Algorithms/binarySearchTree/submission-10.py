class TreeNode:
    def __init__(self, key, val, right=None, left=None):
        self.key = key
        self.val = val
        self.right = right
        self.left = left
class TreeMap:
    
    def __init__(self):
        self.root = None

    def insert(self, key: int, val: int) -> None:
        self.root = self.insert_helper(key, val, self.root)

    def insert_helper(self, key, val, root):
        if not root:
            return TreeNode(key, val)
        if root.key > key:
            root.left = self.insert_helper(key, val, root.left)
        elif root.key < key:
            root.right = self.insert_helper(key, val, root.right)
        else:
            root.val = val
        return root


    def get(self, key: int) -> int:
        return self.get_helper(key, self.root)

    def get_helper(self, key, root):
        if not root:
            return -1
        if root.key > key:
            return self.get_helper(key, root.left)
        elif root.key < key:
            return self.get_helper(key, root.right)
        else:
            return root.val

    def getMin(self) -> int:
        res = self.getMin_helper(self.root)
        return res.val if res != -1 else -1

    def getMin_helper(self, root):
        while root and root.left:
            root = root.left
        return root if root else -1
            
    def getMax(self) -> int:
        root = self.root
        while root and root.right:
            root = root.right
        return root.val if root else -1


    def remove(self, key: int) -> None:
        self.root = self.remove_helper(key, self.root)
    def remove_helper(self, key, curr):
        while curr and curr.key != key:
            if key > curr.key:
                curr = curr.right
            if key < curr.key:
                curr = curr.left
        if not curr:
            return None
        if not curr.left:
            return curr.right
        elif not curr.right:
            return curr.left
        else:
            to_replace = self.getMin_helper(curr.right)
            curr.key = to_replace.key
            curr.val = to_replace.val
            curr.right = self.remove_helper(key, to_replace)
        return curr
    

            

    def getInorderKeys(self) -> List[int]:
        res = []
        self.getInorderKeys_helper(self.root, res)
        return res

    def getInorderKeys_helper(self, root, res):
        if not root:
            return
        self.getInorderKeys_helper(root.left, res)
        res.append(root.key)
        self.getInorderKeys_helper(root.right, res)



