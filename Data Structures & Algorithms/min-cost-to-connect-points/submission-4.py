class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        adj = defaultdict(list)
        for p1 in points:
            for p2 in points:
                if p1 == p2:
                    continue
                
                dist = abs(p1[0] - p2[0]) + abs(p1[1] - p2[1])
                adj[(p1[0], p1[1])].append((dist, (p2[0], p2[1])))
                adj[(p2[0], p2[1])].append((dist, (p1[0], p1[1])))
        
        heap = []

        for w, dest in adj[tuple(points[0])]:
            heapq.heappush(heap, [w, tuple(points[0]), dest]) # w, src, dest
        
        start = tuple(points[0])
        visited = set()
        visited.add(start)
        cost = 0
        while heap and len(visited) < len(points):
            w, src, dest = heapq.heappop(heap)
            if dest in visited:
                continue
            cost += w
            visited.add(dest)
            for nei in adj[dest]:
                dist, point = nei
                if point not in visited:
                    heapq.heappush(heap, [dist, dest, tuple(point)])
        return cost




        
