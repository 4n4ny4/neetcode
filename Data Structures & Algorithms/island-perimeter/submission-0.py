class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        """
        if currently on land and you're traversing through squares nearby 
        and those squares are either water or out of bounds, add one to the perimeter
        """
        def dfs(r, c):
            if (r < 0 or r >= len(grid) or c < 0 or c >= len(grid[0])):
                return 1
            if grid[r][c] == 0:
                return 1
            if (r,c) in visited:
                return 0
            directions = [[0,1], [1,0], [-1,0], [0,-1]]
            visited.add((r,c))
            perimeter = 0
            for dr, dc in directions:
                row, col = dr + r, c + dc
                perimeter += dfs(row, col)
            return perimeter

        visited = set()
        perimeter = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 1:
                    return dfs(i, j)