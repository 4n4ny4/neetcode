class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        prevRow = [1] * n
        for row in range(m - 2, -1, -1):
            curRow = [0] * n
            curRow[-1] = 1
            for col in range(len(curRow) - 2, -1, -1):
                curRow[col] = prevRow[col] + curRow[col + 1]
            prevRow = curRow
        return prevRow[0]


            