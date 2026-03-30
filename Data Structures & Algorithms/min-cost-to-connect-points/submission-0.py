from collections import defaultdict
import heapq

class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        """
        strat:
        - construct graph of every point to every other point (including itself) and the distance
        - apply prims
        """
        adj = defaultdict(list)
        if len(points) <= 1:
            return 0
        # construct graph
        L = 0
        R = L + 1
        for i in range(L, len(points)-1):
            for j in range(R, len(points)):
                r1, c1 = points[i]
                r2, c2 = points[j]
                adj[(r1,c1)].append([r2, c2, abs(r2 - r1) + abs(c2 - c1)])
                adj[(r2,c2)].append([r1, c1, abs(r2 - r1) + abs(c2 - c1)])
        
        # apply prims
        visited = set()
        # weight, node
        minHeap = []
        minCost = 0

        for neirow, neicol, weight in adj[(points[0][0], points[0][1])]:
            heapq.heappush(minHeap, (weight, neirow, neicol))
        visited.add((points[0][0], points[0][1]))

        while minHeap:
            new_weight, row, col = heapq.heappop(minHeap)
            if (row, col) in visited:
                continue
            for neiRow, neiCol, weight in adj[(row, col)]:
                if (neiRow, neiCol) not in visited:
                    heapq.heappush(minHeap, (weight, neiRow, neiCol))
            visited.add((row, col))
            minCost += new_weight
        return minCost
            

        


