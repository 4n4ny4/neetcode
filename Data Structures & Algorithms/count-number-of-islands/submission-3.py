class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        """
        - goal: return number of islands: pockets of 1s
        - strat:
            - start at top left square
            - if you hit a 1, perform dfs (subfunction) to mark all other 1s connected to it 
            that form an island
            - every time you hit a 1 that's unmarked, add 1 to the total count of islands

        """

        def dfs(r, c, visited):
            ROWS, COLS = len(grid), len(grid[0])
            if (r,c) in visited or r == ROWS or c == COLS or grid[r][c] == "0" or min(r,c) < 0:
                return
            visited.add((r,c))
            dfs(r+1, c, visited)
            dfs(r, c+1, visited)
            dfs(r-1, c, visited)
            dfs(r, c-1, visited)
        
        visited = set()
        islandCount = 0
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == "1" and (r,c) not in visited:
                    islandCount += 1
                    dfs(r,c,visited)
        return islandCount



