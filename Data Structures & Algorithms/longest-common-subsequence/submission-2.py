class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        matrix = [[0 for i in range(len(text2) + 1)] for j in range(len(text1) + 1)]
        for r in range(len(text1) - 1, -1, -1):
            for c in range(len(text2)-1, -1, -1):
                if text1[r] == text2[c]:
                    matrix[r][c] = 1 + matrix[r+1][c+1]
                else:
                    matrix[r][c] = max(matrix[r+1][c], matrix[r][c+1])
        return matrix[0][0]
                