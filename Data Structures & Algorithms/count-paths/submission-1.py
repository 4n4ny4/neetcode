class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        """
        strat: use 2-D DP
        iterate from r = rows -1 to 0
            prevRow set to all zeroes
            curRow: set last elem to 1 and rest to zeroes
            iterate from c = cols - 2 to 0
                - curRow[r][c] = prevRow[c] + curRpw[r+1, c]
            prevRow = curRow
        """
        rows, cols = m, n
        prevRow = [0] * cols
        for r in range(rows - 1, -1, -1):
            curRow = [0] * cols
            curRow[cols - 1] = 1
            for c in range(cols - 2, -1, -1):
                curRow[c] = prevRow[c] + curRow[c+1]
            prevRow = curRow
        return prevRow[0]

