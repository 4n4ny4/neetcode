class Solution:
    def solve(self, board: List[List[str]]) -> None:
        """
        - find o's that are not located at the edges and run dfs on them
        - if in the path of dfs we ever come across an o that's an edge, we return false
        - if the dfs returns true, we set all coordinates that are returned to X's
        """

        def dfs(r, c, path):
            if (r == 0 or r == len(board) - 1 or c == 0 or c == len(board[0]) - 1):
                return False
            path.add((r,c))
            directions = [[0,1], [-1,0], [1,0], [0,-1]]
            enclosed = True
            for dr, dc in directions:
                row, col = r + dr, c + dc
                if (0 <= row < len(board) and 0 <= col < len(board[0])):
                    if (row == 0 or row == len(board) - 1 or col == 0 or col == len(board[0]) - 1) and board[row][col] == "O":
                        return False
                    else:
                        if (row, col) not in path and board[row][col] == 'O':
                            enclosed = dfs(row, col, path) and enclosed
            return enclosed
                
        for i in range(1, len(board) - 1):
            for j in range(1, len(board[0]) - 1):
                path = set()
                if board[i][j] == "O":
                    if dfs(i, j, path):
                        for r, c in path:
                            board[r][c] = 'X'

    




        