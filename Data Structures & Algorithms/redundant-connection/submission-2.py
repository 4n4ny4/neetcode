class UnionFind:
    def __init__(self, n):
        self.parents = {i:i for i in range(n + 1)}
        self.ranks = {i:0 for i in range(n + 1)}

    def find(self, node):
        while self.parents[node] != node:
            self.parents[node] = self.parents[self.parents[node]]
            node = self.parents[node]
        return node

    def union(self, node1, node2):
        p1, p2 = self.find(node1), self.find(node2)
        if p1 == p2:
            return True
        if self.ranks[p1] < self.ranks[p2]:
            self.parents[p1] = p2
        if self.ranks[p2] < self.ranks[p1]:
            self.parents[p2] = p1
        else:
            self.parents[p2] = p1
            self.ranks[p1] += 1
        return False
        
class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        uf = UnionFind(len(edges))
        for u, v in edges:
            if uf.union(u, v):
                return [u,v]





 
            