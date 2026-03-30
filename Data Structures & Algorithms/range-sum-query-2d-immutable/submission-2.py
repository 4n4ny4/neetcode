class NumMatrix:
    def __init__(self, matrix: List[List[int]]):
        sum = 0
        for i in range(len(matrix[0])):
            sum += matrix[0][i]
            matrix[0][i] = sum
        vsum = 0
        for i in range(len(matrix)):
            vsum += matrix[i][0]
            matrix[i][0] = vsum
        for i in range(1, len(matrix)):
            for j in range(1, len(matrix[0])):
                matrix[i][j] += matrix[i-1][j] + matrix[i][j-1] - matrix[i-1][j-1]

        self.matrix = matrix

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        full = self.matrix[row2][col2]
        top, left, diag = 0, 0, 0
        if row1 - 1 >= 0:
            top = self.matrix[row1-1][col2]
        if col1 - 1 >= 0:
            left = self.matrix[row2][col1 - 1]
        if row1 - 1 >= 0 and col1 - 1 >= 0:
            diag = self.matrix[row1-1][col1-1]
        
        return full - top - left + diag



# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)