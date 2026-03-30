from collections import deque
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        if not grid:
            return -1
        queue = deque()
        rottenOranges = set()
        ROWS, COLS = len(grid), len(grid[0])
        freeOranges = 0
        minutes = 0

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 2:
                    queue.append((r,c))
                elif grid[r][c] == 1:
                    freeOranges += 1

        minutes = 0
        while queue:
            decreased = False
            for _ in range(len(queue)):
                r, c = queue.popleft()
                directions = [[1,0], [0,1], [-1,0], [0,-1]]
                for dr, dc in directions:
                    row, col = r + dr, c + dc
                    if row in range(ROWS) and col in range(COLS) and min(row,col) >= 0 and grid[row][col] == 1 and (row, col) not in rottenOranges:
                            freeOranges -= 1
                            grid[row][col] = 2
                            queue.append((row,col))
                            rottenOranges.add((row, col))
                            decreased = True
            if decreased: minutes += 1 
        if freeOranges == 0:
            return minutes 
        else:
            return -1


        
