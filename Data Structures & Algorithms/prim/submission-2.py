class Solution:
    def minimumSpanningTree(self, n: int, edges: List[List[int]]) -> int:
        adj = defaultdict(list)
        for u, v, w in edges:
            adj[u].append((w, v))
            adj[v].append((w,u))

        visited = set()
        edges = []
        heap = [(0, 0)]
        totalW = 0
        while heap:
            w, node = heapq.heappop(heap)
            if node in visited:
                continue
            visited.add(node)
            totalW += w
            for neiw, nei in adj[node]:
                if nei not in visited:
                    heapq.heappush(heap, (neiw, nei))
        return totalW if len(visited) == n else -1
