class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        """
        dijkstra's application
        taking the max difference (similar to other problem)

        t = 0.    cost = 2
        
        t = 1.     cost = 5

        t = 2
        """
        heap = [(grid[0][0],(0,0))] # diff, src
        visited = set()
        cost = 0
        while heap:
            diff, src = heapq.heappop(heap)
            if src[0] == len(grid) - 1 and src[1] == len(grid[0]) - 1:
                        return max(cost, diff)
            distances = [[0,1], [1,0], [-1,0], [0,-1]]
            visited.add(src)
            cost = max(cost, diff)
            for dr, dc in distances:
                row, col = src[0] + dr, src[1] + dc
                if (row, col) in visited:
                    continue
                if (0 <= row < len(grid) and (0 <= col < len(grid[0]))):
                    new_cost = max(diff, grid[row][col])
                    heapq.heappush(heap, (new_cost, (row, col)))
        return cost
                


