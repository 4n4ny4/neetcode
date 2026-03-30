class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        l,r = 0, len(matrix) - 1
        while l < r:
            for i in range(r - l):
                top, bottom = l, r
                matrix[top][l + i], matrix[top + i][r], matrix[bottom][r - i], matrix[bottom - i][l] = matrix[bottom - i][l], matrix[top][l + i], matrix[top + i][r], matrix[bottom][r - i]
            l += 1
            r -= 1
        
            