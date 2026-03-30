class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        """
        if the grid is 0 at that pos, increment left by 1 and top down and set that row and col to 0
        else:
            ...
        """
        ROWS, COLS = len(matrix), len(matrix[0])
        for r in range(ROWS):
            for c in range(COLS):
                if matrix[r][c] == 0:
                    matrix[r][c] = 'X'
        print(matrix)
        for r in range(ROWS):
            for c in range(COLS):
                if matrix[r][c] == 'X':
                    for i in range(ROWS):
                        matrix[i][c] = 0 if matrix[i][c] != 'X' else matrix[i][c]
                    for i in range(COLS):
                        matrix[r][i] = 0 if matrix[r][i] != 'X' else matrix[r][i]
        for r in range(ROWS):
            for c in range(COLS):
                if matrix[r][c] == 'X':
                    matrix[r][c] = 0
            # print(matrix)


                  
            
            
        