class TicTacToe:

    def __init__(self, n: int):
        self.grid = [[None for _ in range(n)] for _ in range(n)]

    def move(self, row: int, col: int, player: int) -> int:
        self.grid[row][col] = player
        if self.check_row(row, player) or self.check_col(col, player) or self.check_left_diag(player) or self.check_right_diag(player):
            return player
        return 0

    def check_row(self, row, player):
        for c in range(len(self.grid[0])):
            if self.grid[row][c] != player:
                return False
        return True
    
    def check_col(self, col, player):
        for r in range(len(self.grid)):
            if self.grid[r][col] != player:
                return False
        return True
    
    def check_right_diag(self, player):
        row = 0
        for col in range(len(self.grid[0])):
            if self.grid[row][col] != player:
                return False
            row += 1
        return True
    
    def check_left_diag(self, player):
        col = len(self.grid) - 1
        for row in range(len(self.grid)):
            if self.grid[row][col] != player:
                return False
            col -= 1
        return True

        


# Your TicTacToe object will be instantiated and called as such:
# obj = TicTacToe(n)
# param_1 = obj.move(row,col,player)
