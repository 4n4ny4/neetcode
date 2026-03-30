class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        directions = [[0,1], [-1,0], [0,-1], [1,0]]
        def dfs(r,c):
            visited.add((r,c))
            for dr, dc in directions:
                row, col = r + dr, c + dc
                if 0 <= row < ROWS and 0 <= col < COLS and grid[row][col] == "1" and (row, col) not in visited:
                    dfs(row, col)
            

        visited = set()
        count = 0
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == '1' and (r,c) not in visited:
                    dfs(r, c) 
                    count += 1
        return count