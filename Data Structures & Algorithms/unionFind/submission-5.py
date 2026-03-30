class UnionFind:
    
    def __init__(self, n: int):
        self.n = n
        self.nodes = [i for i in range(n)]
        self.parent = {i: i for i in range(n)}
        self.rank = {i: 1 for i in range(n)}

    def find(self, x: int) -> int:
        if x == self.parent[x]:
            return x
        self.parent[x] = self.find(self.parent[self.parent[x]])
        return self.parent[x]

    def isSameComponent(self, x: int, y: int) -> bool:
        parentX, parentY = self.find(x), self.find(y)
        return parentX == parentY

    def union(self, x: int, y: int) -> bool:
        parentX, parentY = self.find(x), self.find(y)
        if parentX == parentY:
            return False
        if self.rank[parentX] > self.rank[parentY]:
            self.parent[parentY] = parentX
            self.rank[parentX] += self.rank[parentY]
        else:
            self.parent[parentX] = parentY
            self.rank[parentY] += self.rank[parentX]
        return True

    def getNumComponents(self) -> int:
        return len(set(self.find(i) for i in self.nodes))

