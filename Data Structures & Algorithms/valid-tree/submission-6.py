class UnionFind:
    def __init__(self, n):
        self.parents = [i for i in range(n)]
        self.lengths = [1] * n
    def find(self, n):
        if n != self.parents[n]:
            self.parents[n] = self.find(self.parents[n])
        return self.parents[n]
    def union(self, n, m):
        parentn, parentm = self.find(n), self.find(m)
        if parentn != parentm:
            if self.lengths[parentn] > self.lengths[parentm]:
                self.parents[parentm] = parentn
            else:
                self.parents[parentn] = parentm
            return True
        return False
class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        components = n
        uf = UnionFind(n)
        for u, v in edges:
            if uf.union(u,v):
                components -= 1
            else:
                return False
        print(components)
        return components == 1

        