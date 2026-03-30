class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        adj = defaultdict(list)
        for i, (u,v) in enumerate(points):
            for j in range(i+1, len(points)):
                ou, ov = points[j]
                adj[(u,v)].append((ou, ov))
                adj[(ou, ov)].append((u, v))
        
        startx, starty = points[0]
        minHeap = []
        for neix, neiy in adj[(startx, starty)]:
            distance = abs(startx - neix) + abs(starty - neiy)
            heapq.heappush(minHeap, (distance, (startx, starty), (neix, neiy)))
        minCost = 0
        visited = set()
        visited.add((startx, starty))
        while len(visited) < len(points):
            print(minCost)
            dist, s, e = heapq.heappop(minHeap)
            if e in visited:
                continue
            visited.add(e)
            minCost += dist
            u,v = e
            for ou, ov in adj[(u,v)]:
                if (ou, ov) in visited:
                    continue
                neidist = abs(u - ou) + abs(v - ov)
                heapq.heappush(minHeap, (neidist, (u,v), (ou, ov)))
        return minCost


        

