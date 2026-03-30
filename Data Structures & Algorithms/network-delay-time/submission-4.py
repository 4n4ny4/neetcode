class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj = defaultdict(list)
        for u, v, w in times:
            adj[u].append((w,v))


        h = [(0,k)]
        visited = {}

        while h and len(visited) < n:
            w, node = heapq.heappop(h)
            if node in visited:
                continue
            visited[node] = w
            for nei in adj[node]:
                weight, dest = nei
                if nei not in visited:
                    heapq.heappush(h, (weight + w, dest))
        return max(visited.values()) if len(visited) == n else -1
                

        