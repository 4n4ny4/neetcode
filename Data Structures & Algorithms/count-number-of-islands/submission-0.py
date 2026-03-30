from collections import deque
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        count = 0
        points = set()
        ROWS, COLS = len(grid), len(grid[0])
        def bfs(grid: List[List[str]], r:int, c:int):
            queue = deque()
            queue.append((r,c))
            points.add((r,c))
            directions = [-1,0], [0,1], [1,0], [0,-1]
            while queue:
                r, c = queue.popleft()
                # mistake: can't update the same variable r and c, create new var to store og values
                for dr, dc in directions:
                    row, col = r + dr, c + dc
                    if min(row,col) >= 0 and row < ROWS and col < COLS and grid[row][col] == "1" and (row,col) not in points:
                        points.add((row,col))
                        queue.append((row,col))

        if not grid:
            return 0
        else:
            for r in range(ROWS):
                for c in range(COLS):
                    if grid[r][c] == "1" and (r,c) not in points:
                        bfs(grid, r, c)
                        count += 1
            return count
    