class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        directions = [[0,1], [1,0], [0,-1], [-1,0]]
        def dfs(r,c,path):
            if (r,c) in path:
                return
            path.add((r,c))
            for dr, dc in directions:
                row, col = r + dr, c + dc
                if not (0 <= row < len(heights) and 0 <= col < len(heights[0])):
                    continue
                if heights[row][col] >= heights[r][c]:
                    dfs(row, col, path)
        atl = set()
        pac = set()
        for r in range(len(heights)):
            dfs(r,0,pac)
        for c in range(len(heights[0])):
            dfs(0,c,pac)
        
        for r in range(len(heights)):
            dfs(r, len(heights[0]) - 1, atl)
        for c in range(len(heights[0])):
            dfs(len(heights) - 1, c, atl)
        print(atl)
        print(pac)
        return [[r, c] for (r,c) in atl & pac]

