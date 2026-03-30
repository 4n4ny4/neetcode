class Solution:
    def solve(self, board: List[List[str]]) -> None:
        ROWS, COLS = len(board), len(board[0])
        def dfs(r, c):
            if min(r,c) < 0 or r == ROWS or c == COLS or board[r][c] != 'O':
                return
            print(r,c)
            board[r][c] = 'T'
            neighbors = [[0,1], [1,0], [0,-1], [-1,0]]
            for dr, dc in neighbors:
                dfs(r + dr, c + dc)
        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] == 'O' and (r in [0, ROWS - 1] or c in [0, COLS - 1]):
                    dfs(r,c)

        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] == 'O':
                    board[r][c] = 'X'

        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] == 'T':
                    board[r][c] = 'O'
            
        