class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        """
        strat:
        - finding path with smallest sum == finding the path with the smallest max node
        - dijkstras
        """
        visited = set()
        minHeap = [(grid[0][0], (0,0))]
        while minHeap:
            maxdist, currnode = heapq.heappop(minHeap)
            if currnode in visited:
                continue
            visited.add(currnode)
            if currnode == (len(grid) - 1, len(grid) - 1):
                return maxdist
            neighbors = [[0,1], [1,0], [0,-1], [-1,0]]
            for dr, dc in neighbors:
                if (currnode[0] + dr, currnode[1] + dc) not in visited and min(currnode[0] + dr, currnode[1] + dc) >= 0 and max(currnode[0] + dr, currnode[1] + dc) < len(grid):
                    nei = (currnode[0] + dr, currnode[1] + dc)
                    neiweight = grid[currnode[0] + dr][currnode[1] + dc]
                    if nei not in visited:
                        heapq.heappush(minHeap, (max(neiweight, maxdist), (currnode[0] + dr, currnode[1] + dc)))



        