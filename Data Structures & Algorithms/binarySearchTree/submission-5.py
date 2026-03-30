class TreeNode:
    def __init__(self, key, val, left=None, right=None):
        self.key = key
        self.val = val
        self.left = left
        self.right = right

class TreeMap:
    
    def __init__(self):
        self.root = None

    def insert(self, key: int, val: int) -> None:
        if not self.root:
            self.root = TreeNode(key, val)
            return
        curr = self.root
        while True:
            if curr.key < key:
                if not curr.right:
                    curr.right = TreeNode(key, val)
                    return
                curr = curr.right
            elif curr.key > key:
                if not curr.left:
                    curr.left = TreeNode(key, val)
                    return
                curr = curr.left
            else:
                curr.val = val
                return
        
    def get(self, key: int) -> int:
        curr = self.root
        while curr:
            if curr.key > key:
                curr = curr.right
            elif curr.key < key:
                curr = curr.left
            else:
                return curr.val
        return -1


    def getMin(self) -> int:
        min_node = self.findMin(self.root)
        return min_node.val if min_node else -1
    
    def findMin(self, curr):
        while curr and curr.left:
            curr = curr.left
        return curr 


    def getMax(self) -> int:
        curr = self.root
        while curr and curr.right:
            curr = curr.right
        return curr.val if curr else -1


    def remove(self, key: int) -> None:
        self.root = self.remove_helper(self.root, key)

    def remove_helper(self, curr, key):
        if not curr:
            return None
        if curr.key > key:
            curr.right = self.remove_helper(curr.right)
        elif curr.key < key:
            curr.left = self.remove_helper(curr.left)
        else:
            if not curr.right:
                return curr.left
            elif not curr.left:
                return curr.right
            else:
                min_node = self.findMin(curr.right)
                curr.key = min_node.key
                curr.val = min_node.val
                curr.right = self.remove_helper(curr.right, curr.key)
        return curr


    def getInorderKeys(self) -> List[int]:
        path = []
        self.getPath(self.root, path)
        return path

    def getPath(self, curr, path):
        if not curr:
            return
        self.getPath(curr.left, path)
        path.append(curr.key)
        self.getPath(curr.right, path)
    

