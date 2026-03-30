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
        def insert_helper(root, key, val):
            if not root:
                return TreeNode(key, val)
            if key > root.key:
                root.right = insert_helper(root.right, key, val)
            elif key < root.key:
                root.left = insert_helper(root.left, key, val)
            else:
                root.val = val
            return root
        self.root = insert_helper(self.root, key, val)
        self.debug(self.root)

    def get(self, key: int) -> int:
        def get_val(root, key):
            if not root:
                return None
            if root.key == key:
                return root.val
            if key > root.key:
                ans = get_val(root.right, key)
                if ans:
                    return ans
            else:
                ans = get_val(root.left, key)
                if ans:
                    return ans
            return None
        res = get_val(self.root, key)
        return res if res else -1
        
    def getMin(self) -> int:
        curr = self.root
        while curr and curr.left:
            curr = curr.left
        return curr.val if curr else -1

    def getMax(self) -> int:
        curr = self.root
        while curr and curr.right:
            curr = curr.right
        return curr.val if curr else -1

    def remove(self, key: int) -> None:
        """
               5
           4       8
         2   6   7   10
        1 3 5 8 6 8 9 11

        """
        def remove_helper(root, key):
            if not root:
                return None
            
            if root.key > key:
                remove_helper(root.right, key)
            elif root.key < key:
                remove_helper(root.left, key)
            else:
                if not root.right:
                    return root.left
                if not root.left:
                    return root.right
                else:
                    sub = root.right
                    while sub.left:
                        sub = sub.left
                    root.key = sub.key
                    root.val = sub.val
                    root.right = remove_helper(root.right, sub.key)
                return root
        self.root = remove_helper(self.root, key)

    def getInorderKeys(self) -> List[int]:
        def getInorderHelper(root, path):
            if not root:
                return 
            getInorderHelper(root.left, path)
            path.append(root.key)
            getInorderHelper(root.right, path)
        res = []
        getInorderHelper(self.root, res)
        return res
    
    def debug(self, root):
        print(self.getInorderKeys())



