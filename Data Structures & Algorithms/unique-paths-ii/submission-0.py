class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        ROWS, COLS = len(obstacleGrid), len(obstacleGrid[0])
        bottom = [0] * (COLS +1)
        bottom[COLS-1] = 1
        for i in range(ROWS - 1, -1, -1):
            nxt = [0] * (COLS +1)
            for j in range(COLS - 1, -1, -1):
                if obstacleGrid[i][j] == 1:
                    nxt[j] = 0
                else:
                    nxt[j] = nxt[j+1] + bottom[j]
            bottom = nxt
        return nxt[0]
