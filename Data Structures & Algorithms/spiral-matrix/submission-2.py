class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        ROWS, COLS = len(matrix), len(matrix[0])
        visited = set()
        res = []
        directions = [[0,1], [1,0], [0,-1], [-1,0]]

        def dfs(r, c, di):
            if len(res) == (ROWS * COLS):
                return 
            res.append(matrix[r][c])
            visited.add((r,c))
            for dr, dc in directions:
                row, col = r + directions[di][0], c + directions[di][1]
                if 0 <= row < ROWS and 0 <= col < COLS and (row, col) not in visited:
                    dfs(row, col, di)
                else:
                    di = (di + 1) % 4
                    row, col = r + directions[di][0], c + directions[di][1]
                    if 0 <= row < ROWS and 0 <= col < COLS and (row, col) not in visited:
                        dfs(row, col, di)
        dfs(0,0,0)
        return res
