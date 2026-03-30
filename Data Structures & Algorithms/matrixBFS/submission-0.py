from collections import deque
class Solution:
    def shortestPath(self, grid: List[List[int]]) -> int:
        if not grid:
            return -1
        ROWS, COLS = len(grid), len(grid[0])
        queue = deque()
        points = set()
        queue.append((0,0))

        def bfs(r,c):
            length = 0
            while queue:
                length += 1
                for _ in range(len(queue)):
                    r, c = queue.popleft()
                    if r == ROWS -1 and c == COLS - 1:
                        return length - 1
                    directions = [[0,1], [1,0], [0,-1], [-1,0]]
                    for dr, dc in directions:
                        row, col = r + dr, c + dc
                        if row not in range(ROWS) or col not in range(COLS) or (row,col) in points or min(row, col) < 0 or grid[row][col] == 1:
                            continue
                        queue.append((row, col))
                        points.add((row,col))
            return -1



        return bfs(0,0)

