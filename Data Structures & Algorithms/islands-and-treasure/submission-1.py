class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        """
        perform bfs on every treasure chest
        """
        q = deque()
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 0:
                    q.append((i, j))

        directions = [[0,1], [1,0], [0,-1], [-1,0]]
        while q:
            r,c = q.popleft()
            for dr, dc in directions:
                row, col = r + dr, c + dc
                if (row >= len(grid) or row < 0 or col >= len(grid[0]) or col < 0) or grid[row][col] == -1:
                    continue
                    
                if grid[row][col] > grid[r][c] + 1:
                    grid[row][col] = grid[r][c] + 1
                    q.append((row,col))

