class UnionFind:
    def __init__(self, n):
        self.parent = {i: i for i in range(1, n + 1)}
        self.rank = {i: 0 for i in range(1, n + 1)}

    def findParent(self, n):
        if self.parent[n] != n:
            self.parent[n] = self.findParent(self.parent[n])
        return self.parent[n]

    def union(self, n1, n2):
        p1, p2 = self.findParent(n1), self.findParent(n2)
        if self.rank[p1] > self.rank[p2]:
            self.parent[p1] = p2
            self.rank[p1] += self.rank[p2]
        else:
            self.parent[p2] = p1
            self.rank[p2] += self.rank[p1]
class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        uf = UnionFind(len(edges))
        for u, v in edges:
            p1, p2 = uf.findParent(u), uf.findParent(v)
            uf.union(u, v)
            if p1 == p2:
                return [u, v]


        