from collections import deque
class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        maxSize = 0
        points = set()
        ROWS, COLS = len(grid), len(grid[0])

        if not grid:
            return 0
        else:
            def bfs(r: int, c:int):
                queue = deque()
                queue.append((r,c))
                points.add((r,c))
                size = 1
                while queue:
                    directions = [[1,0], [0,1], [-1,0], [0,-1]]
                    r, c = queue.popleft()
                    for dr, dc in directions:
                        row, col = dr + r, dc + c
                        if row in range(ROWS) and col in range(COLS) and (row,col) not in points and grid[row][col] == 1:
                            size += 1
                            points.add((row,col))
                            queue.append((row,col))
                print(size)
                return size
            
            for r in range(ROWS):
                for c in range(COLS):
                    if grid[r][c] == 1 and (r,c) not in points:
                        islandSize = bfs(r, c)
                        print(islandSize)
                        maxSize = max(islandSize, maxSize)
            return maxSize
