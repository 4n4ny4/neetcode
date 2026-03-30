class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rowMap = {i:[] for i in range(9)}
        colMap = {i:[] for i in range(9)}
        squareMap = {}
        for r in range(len(board)):
            for c in range(len(board[0])):
                if (r//3) + (c//3) * 3 not in squareMap.keys():
                    squareMap[(r//3) + (c//3) * 3] = set()
                if board[r][c] != '.':
                    if board[r][c] in squareMap[(r//3) + (c//3) * 3]:
                        return False
                    squareMap[(r//3) + (c//3) * 3].add(board[r][c])
                    if board[r][c] in rowMap[r]:
                        return False
                    if board[r][c] in colMap[c]:
                        return False
                    rowMap[r].append(board[r][c])
                    colMap[c].append(board[r][c])
        return True

