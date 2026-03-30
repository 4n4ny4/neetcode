class Solution:
    def countPaths(self, grid: List[List[int]]) -> int:
        # hash with tuples NOT lists
        # count defined in the outer fucntion is accessible from inner
        # function but in a read-only manner
        if not grid:
            return
        ROWS, COLS = len(grid), len(grid[0])
        visited = set()

        if grid[0][0] == 1 or grid[ROWS -1][COLS - 1] == 1:
            return 0
        def dfs(grid, r, c):
            if r not in range(ROWS) or c not in range(COLS) or min(r,c) < 0 or (r,c) in visited or grid[r][c] == 1:
                return 0
            if r == ROWS - 1 and c == COLS - 1:
                return 1
            visited.add((r,c))
            directions = [[1,0], [0,1], [-1,0], [0,-1]]
            count = 0
            for dr, dc in directions:
                row, col = dr + r, dc + c
                count += dfs(grid, row, col)
            visited.remove((r,c))
            return count
        return dfs(grid, 0, 0)


