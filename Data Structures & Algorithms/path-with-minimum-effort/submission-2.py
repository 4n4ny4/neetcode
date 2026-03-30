class Solution:
    def minimumEffortPath(self, heights: List[List[int]]) -> int:
        """
        dijkstra's
        """
        q = [(0,0,0)] # cost, r, c
        cache = {}
        directions = [[1,0], [-1,0], [0,1], [0,-1]]
        effort = 0
        while q:
            cost, r, c = heapq.heappop(q)
            if (r,c) == (len(heights) - 1, len(heights[0]) - 1):
                return cost
            if (r,c) in cache:
                continue
            cache[(r,c)] = cost
            for dr, dc in directions:
                row, col = r + dr, c + dc
                if (0 <= row < len(heights) and (0 <= col < len(heights[0]))) and (row,col) not in cache:
                    new_eff = abs(heights[row][col] - heights[r][c])
                    heapq.heappush(q, (max(abs(heights[row][col] - heights[r][c]), cost), row, col))
        return 0
                
                        


                
