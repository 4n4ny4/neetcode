class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        visited = set()
        def dfs(r, c):
            if r < 0 or r >= len(grid) or c < 0 or c >= len(grid[0]):
                return 0
            if (r,c) in visited or grid[r][c] == 0:
                return 0
            visited.add((r,c))
            opt1 = dfs(r + 1, c)
            opt2 = dfs(r - 1, c) 
            opt3 = dfs(r, c + 1)
            opt4 = dfs(r, c-1)
            return 1 + opt1 + opt2 + opt3 + opt4
        size = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 1:
                    ret = dfs(i, j)
                    print(ret)
                    size = max(size, ret)
        return size

