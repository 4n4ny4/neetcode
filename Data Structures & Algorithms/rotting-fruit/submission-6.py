from collections import deque
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        visited = set()
        queue = deque()
        
        def bfs():
            nonlocal freshCount
            ROWS, COLS = len(grid), len(grid[0])
            length = 0
            while queue and freshCount > 0:
                for _ in range(len(queue)):
                    r, c = queue.popleft()
                    directions = [[1,0], [0,1], [0,-1], [-1,0]]
                    for dr, dc in directions:
                        row, col = r + dr, c + dc
                        if min(row,col) < 0 or row == ROWS or col == COLS or grid[row][col] == 0 or (row,col) in visited:
                            continue
                        if grid[row][col] == 1:
                            freshCount -= 1
                        grid[row][col] = 2
                        queue.append((row, col))
                        visited.add((row,col))
                length += 1
            return length if freshCount == 0 else -1

        freshCount = 0
        ROWS, COLS = len(grid), len(grid[0])
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    freshCount += 1
                if grid[r][c] == 2:
                    queue.append((r,c))
            
        return bfs()

           
