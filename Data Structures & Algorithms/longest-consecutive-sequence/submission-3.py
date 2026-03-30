class UnionFind:
    def __init__(self, n):
        self.parents = [i for i in range(n)]
        self.ranks = [0 for i in range(n)]
    def find(self, n):
        print(n)
        while n != self.parents[n]:
            self.parents[n] = self.parents[self.parents[n]]
            n = self.parents[n]
        return n
    def union(self, node1, node2):
        root1, root2 = self.find(node1), self.find(node2)
        if root1 == root2:
            return False
        else:
            if self.ranks[root1] > self.ranks[root2]:
                self.parents[root2] = root1
            elif self.ranks[root2] > self.ranks[root1]:
                self.parents[root1] = root2
            else:
                self.parents[root2] = root1
                self.ranks[root1] += 1
        return True

class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        """
        """
        uf = UnionFind(len(nums))
        if not nums:
            return 0
        
        maxSize = 1
        for i, n in enumerate(nums):
            size = 1
            if n-1 not in nums:
                while n + 1 in nums:
                    if uf.union(nums.index(n+1), i):
                        size += 1
                    n = n + 1
                maxSize = max(maxSize, size)
        return maxSize
