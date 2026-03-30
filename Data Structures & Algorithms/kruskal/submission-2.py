class UnionFind:
    def __init__(self, n):
        self.parents = [i for i in range(n)]
        self.length = [1] * n
    def find(self, x):
        if x != self.parents[x]:
            self.parents[x] = self.find(self.parents[x])
        return self.parents[x]
    def union(self, x, y):
        parentx, parenty = self.find(x), self.find(y)
        if parentx != parenty:
            if self.length[parentx] > self.length[parenty]:
                self.parents[parenty] = parentx
                self.length[parentx] += self.length[parenty]
            else:
                self.parents[parentx] = parenty
                self.length[parenty] += self.length[parentx]
            return True
        return False
class Solution:
    def minimumSpanningTree(self, n: int, edges: List[List[int]]) -> int:
        minHeap = []
        for n1, n2, weight in edges:
            heapq.heappush(minHeap, [weight, n1, n2])
        total = 0
        components = n
        unionf = UnionFind(n)
        while components > 1 and minHeap:
            weight, n1, n2 = heapq.heappop(minHeap)
            if not unionf.union(n1, n2):
                continue
            total += weight
            components -= 1
        return total if components == 1 else -1


