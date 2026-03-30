
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid:
            return 0

        ROWS, COLS = len(grid), len(grid[0])
        traversed = set()

        def dfs(r, c):
            if r not in range(ROWS) or c not in range(COLS) or grid[r][c] == "0" or (r, c) in traversed:
                return
            traversed.add((r,c))
            directions = [[0,1], [1,0], [-1,0], [0,-1]]
            for dr, dc in directions:
                row, col = dr + r, dc + c
                dfs(row, col)
            

        count = 0
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == "1" and (r,c) not in traversed:
                    dfs(r,c)
                    count += 1
        return count

            