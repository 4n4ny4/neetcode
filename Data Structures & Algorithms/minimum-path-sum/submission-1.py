class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        """
        two arrays: prev, curr
        curr[i] = min(grid[i], prev[i], curr[i + 1])
        """
        ROWS, COLS = len(grid), len(grid[0])
        prev = [float('inf')] * (COLS + 1)
        prev[COLS - 1] = 0
        for i in range(ROWS - 1, -1, -1):
            curr = grid[i] + [float('inf')]
            for j in range(COLS - 1, -1, -1):
                print((i, j))
                curr[j] = min(prev[j], curr[j + 1]) + grid[i][j]
            prev = curr
        return curr[0]
              