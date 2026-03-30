class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        map = defaultdict(set)
        for i in range(9):
            hash = set()
            for j in range(9):
                if board[i][j] == '.':
                    continue
                if board[i][j] in hash:
                    return False
                hash.add(board[i][j])
                if board[i][j] in map[(i//3, j//3)]:
                    return False
                map[(i//3, j//3)].add(board[i][j])

        for i in range(9):
            s = set()
            for j in range(9):
                if board[j][i] == '.':
                    continue
                if board[j][i] in s:
                    return False
                s.add(board[j][i])
        return True

        