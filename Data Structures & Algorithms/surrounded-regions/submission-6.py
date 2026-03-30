class Solution:
    def solve(self, board: List[List[str]]) -> None:
        ROWS, COLS = len(board), len(board[0])

        def dfs(r, c):
            if not (0 <= r < ROWS and 0 <= c < COLS):
                return
            if board[r][c] == "O":
                board[r][c] = "T"
            else:
                return
            dfs(r + 1, c)
            dfs(r, c+1)
            dfs(r - 1, c)
            dfs(r, c-1)

        
        for r in range(ROWS):
            if board[r][0] == "O":
                dfs(r,0)
            if board[r][COLS-1] == "O":
                dfs(r, COLS-1)
        for c in range(COLS):
            if board[0][c] == "O":
                dfs(0,c)
            if board[ROWS - 1][c] == "O":
                dfs(ROWS-1, c)
        

        for i in range(ROWS):
            for j in range(COLS):
                if board[i][j] == "O":
                    board[i][j] = "X"
        
        for i in range(ROWS):
            for j in range(COLS):
                if board[i][j] == "T":
                    board[i][j] = "O"

        
        