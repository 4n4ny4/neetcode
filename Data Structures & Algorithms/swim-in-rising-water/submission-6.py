class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        visited = set()
        minHeap = [[grid[0][0],0,0]]
        shortestKs = {}
        while minHeap:
            print(minHeap)
            k, u, v = heapq.heappop(minHeap)
            if (u,v) == (len(grid) - 1, len(grid) - 1):
                return k
            if (u,v) in visited:
                continue
            visited.add((u,v))
            shortestKs[(u,v)] = k
            nei = [[0,1], [1,0], [0,-1], [-1,0]]
            for dr, dc in nei:
                row, col = u + dr, v + dc
                if min(row, col) < 0 or row >= len(grid) or col >= len(grid[0]) or (row, col) in visited:
                    continue
                heapq.heappush(minHeap, [max(grid[row][col], k), row, col])