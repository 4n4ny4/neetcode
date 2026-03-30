class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        """
        if the grid is 0 at that pos, increment left by 1 and top down and set that row and col to 0
        else:
            ...
        """
        ROWS, COLS = len(matrix), len(matrix[0])

        firstCol = any(matrix[r][0] == 0 for r in range(ROWS))
        firstRow = any(matrix[0][c] == 0 for c in range(COLS))
        for r in range(ROWS):
            for c in range(COLS):
                if matrix[r][c] == 0:
                    matrix[0][c] = 0
                    matrix[r][0] = 0
        
        for r in range(1, ROWS):
            if matrix[r][0] == 0:
                for c in range(1, COLS):
                    matrix[r][c] = 0
        
        for c in range(1, COLS):
            if matrix[0][c] == 0:
                for r in range(1, ROWS):
                    matrix[r][c] = 0
        
        if firstCol:
            for r in range(ROWS):
                matrix[r][0] = 0
        if firstRow:
            for c in range(COLS):
                matrix[0][c] = 0

                    


                  
            
            
        