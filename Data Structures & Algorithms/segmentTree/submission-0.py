class SegmentNode:
    def __init__ (self, total: int, L: int, R: int):
        self.total = total
        self.L = L
        self.R = R
        self.left = None
        self.right = None

class SegmentTree:
    def build(self, nums, L, R):
        if L == R:
            return SegmentNode(nums[L], L, R)
        M = (L + R) // 2
        root = SegmentNode(0,L, R)
        root.left = self.build(nums, L, M)
        root.right = self.build(nums, M+1, R)
        root.total = root.right.total + root.left.total
        return root

    def __init__(self, nums: List[int]):
        self.root = self.build(nums, 0, len(nums) -1)
  
    def update(self, index: int, val: int) -> None:
        self.updateHelper(self.root, index, val)

    def updateHelper(self, root, index, val):
        if root.L == root.R:
            root.total = val
            return 
        M = (root.L + root.R) // 2
        if index > M:
            self.updateHelper(root.right, index, val)
        else:
            self.updateHelper(root.left, index, val)
        root.total = root.right.total + root.left.total      
    
    def query(self, L: int, R: int) -> int:
        return self.queryHelper(self.root, L, R)

    def queryHelper(self, root, L, R):
        if L == root.L and R == root.R:
            return root.total
        M = (root.L + root.R) // 2
        if R <= M:
            return self.queryHelper(root.left, L, R)
        if L > M:
            return self.queryHelper(root.right, L, R)
        else:
            return self.queryHelper(root.left, L, M) + self.queryHelper(root.right, M+1, R)


