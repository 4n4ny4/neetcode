class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        """
        - dijkstras except on a grid
        """
        ROWS, COLS = len(grid), len(grid[0])
        minHeap = []
        minDistances = {}
        start = (grid[0][0],0,0)
        heapq.heappush(minHeap, start)
        nei = [[1,0], [0, 1]]
        while minHeap:
            weight, r, c = heapq.heappop(minHeap)
            if (r,c) in minDistances:
                continue
            minDistances[(r,c)] = weight
            for dr, dc in nei:
                row, col = dr + r, c+ dc
                if not (0 <= row < len(grid)) or not(0 <= col < len(grid[0])) or (row, col) in minDistances:
                    continue
                heapq.heappush(minHeap, (weight + grid[row][col], row, col))
        print(minDistances)
        return minDistances[(ROWS - 1, COLS - 1)]
                


        