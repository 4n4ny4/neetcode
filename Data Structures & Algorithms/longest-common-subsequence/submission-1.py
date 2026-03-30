
class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        matrix = [[0] * (len(text1) + 1) for _ in range(len(text2) + 1)]
        for i in range(len(text2) - 1, -1, -1):
            for j in range(len(text1) - 1, -1, -1):
                if text2[i] == text1[j]:
                    matrix[i][j] = 1 + matrix[i+1][j+1]
                else:
                    matrix[i][j] = max(matrix[i+1][j], matrix[i][j+1])
        return matrix[0][0]







        # grid = [[0] * (len(text2) + 1) for _ in range(len(text1) + 1)]
        # for i in range(len(text1) -1, -1, -1):
        #     for j in range(len(text2) -1, -1, -1):
        #         if text1[i] == text2[j]:
        #             grid[i][j] = 1 + grid[i +1][j+1]
        #         else:
        #             grid[i][j] = max(grid[i+1][j], grid[i][j+1])
        # return grid[0][0]
                    
    #     c r a b t
    # c.  1.0.0.0 0
    # a.  0 0 1 0 0
    # r.  0 1 0 0 0
        
