class Graph:
    
    def __init__(self):
        self.root = None
        self.edges = defaultdict(set)

    def addEdge(self, src: int, dst: int) -> None:
        if dst not in self.edges[src]:
            self.edges[src].add(dst)


    def removeEdge(self, src: int, dst: int) -> bool:
        if dst in self.edges[src]:
            self.edges[src].remove(dst)
            return True
        return False

    def hasPath(self, src: int, dst: int) -> bool:
        q = deque()
        q.append(src)
        while q:
            curr = q.popleft()
            if curr == dst:
                return True
            for v in self.edges[curr]:
                q.append(v)
        return False

