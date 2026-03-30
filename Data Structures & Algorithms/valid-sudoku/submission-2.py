class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # check if a row contains the digits 1 - 9 w/o duplicates
        # (0,0), (0,1), (0,2), (1,0), (1,2), (1,1), (2,0), (2,1), (2,2)
        hrow = {i: set() for i in range(len(board))}
        vcol = {i: set() for i in range(len(board))}
        squares = {}
        for i in range(len(board)):
            for j in range(len(board)):
                if board[i][j] in hrow[i]:
                    return False
                if board[i][j] != '.':
                    hrow[i].add(board[i][j])
                if board[i][j] in vcol[j]:
                    return False
                if board[i][j] != '.':
                    vcol[j].add(board[i][j])
                if (i//3) + 3 * (j//3) not in squares.keys():
                    squares[(i//3) + 3 * (j//3)] = set()
                if board[i][j] in squares[(i//3) + 3 * (j//3)]:
                    return False
                if board[i][j] != '.':
                    squares[(i//3) + 3 * (j//3)].add(board[i][j])
        return True
