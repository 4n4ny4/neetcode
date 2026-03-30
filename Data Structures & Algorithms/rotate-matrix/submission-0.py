class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        l, r = 0, len(matrix) - 1
        while l < r:
            top, bottom = l, r
            for i in range(r - l):
                bl = matrix[bottom - i][l]
                tl = matrix[top][l + i]
                tr = matrix[top + i][r]
                br = matrix[bottom][r - i]
                matrix[bottom - i][l], matrix[top][l + i], matrix[top + i][r], matrix[bottom][r - i] = br, bl, tl, tr
            r -= 1
            l += 1




