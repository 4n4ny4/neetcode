class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        squareset = defaultdict(list)
        vset = set()
        hset = set()

        for i in range(len(board)):
            hset.clear()
            for j in range(len(board[0])):

                if board[i][j] in hset and board[i][j] != ".":
                    print("a", i, j)
                    return False
                if board[j][i] in vset and board[j][i] != ".":
                    print("b")
                    return False
                if board[i][j] != "." and board[i][j] in squareset[(i//3, j//3)]:
                    print("c")
                    return False
                squareset[(i//3, j//3)].append(board[i][j])
                hset.add(board[i][j])
                vset.add(board[j][i])
            vset.clear()
        return True
        

        
        
