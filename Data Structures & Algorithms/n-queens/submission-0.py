class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        """
        """
        numQueens = n
        layouts = []
        layout = []

        def validator(i, j, queens):
            for r, c in queens:
                if i == r or j == c or (r + c == i + j) or (r-c == i-j):
                    return False
            return True

        def board(row):
            if row == n:
                # Convert positions into board representation
                board = []
                for r, c in layout:
                    row_representation = ['.'] * n
                    row_representation[c] = 'Q'
                    board.append(''.join(row_representation))
                layouts.append(board)
                return

        def dfs(row):
            if row == n:
                board = []
                for r, c in layout:
                    row_representation = ['.'] * n
                    row_representation[c] = 'Q'
                    board.append(''.join(row_representation))
                layouts.append(board)
                return
            # if space is valid given layout so far, add queen
            for col in range(n):
                if validator(row, col, layout):
                    layout.append((row, col))
                    dfs(row + 1)
                    layout.pop()
        dfs(0)
        return layouts

        

