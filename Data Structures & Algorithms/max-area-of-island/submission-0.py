from collections import deque
class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        points = set()
        maxSize = 0
        if not grid:
            return 0
        else:
            ROWS, COLS = len(grid), len(grid[0])
            def dfs(r: int, c:int):
                if (r not in range(ROWS)) or (c not in range(COLS)) or ((r,c) in points) or grid[r][c] == 0:
                    return 0
                points.add((r,c))
                return (1 + dfs(r + 1, c)
                           + dfs(r - 1, c)
                           + dfs(r, c + 1)
                           + dfs(r, c - 1))
            for r in range(ROWS):
                for c in range(COLS):
                    # if grid[r][c] == "1" and (r,c) not in points:
                    maxSize = max(dfs(r, c), maxSize)
            return maxSize



"""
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
                        if row in range(ROWS) and col in range(COLS) and (row,col) not in points and grid[row][col] == "1":
                            size += 1
                            points.add((row,col))
                            queue.append((row,col))
                print(size)
                return size
"""