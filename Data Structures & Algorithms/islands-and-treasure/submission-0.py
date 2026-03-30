from collections import deque
class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        """
        - traverse through the graph and for each land cell you find,
        perform BFS on it and store the shortest distance to a treasure chest in 
        that cell
        """
        def bfs(queue, visited, length):
            while queue:
                for _ in range(len(queue)):
                    r, c = queue.popleft()
                    if (r,c) not in visited:
                        visited.add((r,c))
                    if grid[r][c] == 0:
                        return length
                    neighbors = [(0,1), (1,0),(-1,0), (0,-1)]
                    for dr, dc in neighbors:
                        row, col = r + dr, c + dc
                        if min(row, col) < 0 or row >= len(grid) or col >= len(grid[0]) or (row, col) in visited or grid[row][col] == -1:
                            continue
                        queue.append((row, col))
                length += 1
            return 2**31 - 1
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == 2 **31 - 1:
                    q = deque()
                    q.append((r,c))
                    v = set()
                    grid[r][c] = bfs(q, v, 0)

