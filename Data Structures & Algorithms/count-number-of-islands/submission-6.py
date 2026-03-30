class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        visited = set()
        def bfs(r, c):
            q = deque()
            q.append((r,c))
            while q:
                r, c = q.popleft()
                if r >= len(grid) or c >= len(grid[0]) or min(r, c) < 0 or (r,c) in visited or grid[r][c] == '0':
                    continue
                visited.add((r,c))
                for dr, dc in [(0,1), (0,-1), (1,0), (-1,0)]:
                    row, col = r + dr, c + dc
                    if row >= len(grid) or col >= len(grid[0]) or min(row, col) < 0 or (row,col) in visited or grid[row][col] == '0':
                        continue
                    q.append((row, col))
            return
        numIslands = 0
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if (r,c) not in visited and grid[r][c] == '1':
                    bfs(r,c)
                    print('here')
                    numIslands += 1
        return numIslands

