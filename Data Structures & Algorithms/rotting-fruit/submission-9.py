from collections import deque
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        def bfs(freshCount):
            directions = [[0,1], [1,0], [-1,0], [0,-1]]
            time = 0
            while q and freshCount > 0:
                time += 1
                for _ in range(len(q)):
                    r, c = q.popleft()
                    for dr, dc in directions:
                        row, col = r + dr, c + dc
                        if (0 <= row < len(grid)) and (0 <= col < len(grid[0])) and grid[row][col] == 1:
                            freshCount -= 1
                            grid[row][col] = 2
                            q.append((row, col))
            return time

        q = deque() 
        freshCount = 0                
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 2:
                    q.append((i, j))
                if grid[i][j] == 1:
                    freshCount += 1
        t = bfs(freshCount)
        print(grid)
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 1:
                    return -1
        return t
        