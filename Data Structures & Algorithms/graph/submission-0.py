class Graph:
    
    def __init__(self):
        self.adjList = {}


    def addEdge(self, src: int, dst: int) -> None:
        if src not in self.adjList:
            self.adjList[src] = []
        if dst not in self.adjList:
            self.adjList[dst] = []
        if src != dst and dst not in self.adjList[src]:
            self.adjList[src].append(dst)

    def removeEdge(self, src: int, dst: int) -> bool:
        if dst not in self.adjList or src not in self.adjList:
            return False
        else:
            if dst in self.adjList[src]:
                self.adjList[src].remove(dst)
                return True
            return False


    def hasPath(self, src: int, dst: int) -> bool:
        visited = set()
        def dfs(node:int, dst:int):
            if node in visited:
                return False
            if node == dst:
                return True
            visited.add(node)
            for neighbor in self.adjList[node]:
                if dfs(neighbor, dst):
                    return True
            return False
        return dfs(src, dst)