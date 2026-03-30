class UnionFind:
    
    def __init__(self, n: int):
        self.n = n
        self.parents = [i for i in range(n)]
        self.rank = [1] * n


    def find(self, x: int) -> int:
        while self.parents[x] != x:
            self.parents[x] = self.parents[self.parents[x]]
            x = self.parents[x]
        return x

    def isSameComponent(self, x: int, y: int) -> bool:
        return self.find(x) == self.find(y)


    def union(self, x: int, y: int) -> bool:
        p1 = self.find(x)
        p2 = self.find(y)
        if p1 == p2:
            return False
        if self.rank[p1] < self.rank[p2]:
            self.parents[p1] = p2
            self.rank[p2] += self.rank[p1]
        else:
            self.parents[p2] = p1
            self.rank[p1] += self.rank[p2]
        return True
        
    def getNumComponents(self) -> int:
        components = set()
        for i in range(self.n):
            components.add(self.find(i))
        return len(components)

