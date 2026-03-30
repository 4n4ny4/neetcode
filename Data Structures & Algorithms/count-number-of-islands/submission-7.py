class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        visited = set()
        def dfs(r, c):
            if r >= len(grid) or r < 0 or c >= len(grid[0]) or c < 0:
                return 
            if (r,c) in visited or grid[r][c] == "0":
                return 
            visited.add((r,c))
            directions = [[0,1], [1,0], [-1,0], [0,-1]]
            for dr, dc in directions:
                row, col = r + dr, c + dc
                dfs(row, col)


        total = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == "1" and (i, j) not in visited:
                    dfs(i, j)
                    total += 1
        return total