class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        bottom = [0] * (n + 1)
        bottom[n-1] = 1
        for i in range(m):
            nxt = [0] * (n + 1)
            for j in range(n-1, -1, -1):
                nxt[j] = nxt[j+1] + bottom[j]
            print(bottom, nxt)
            bottom = nxt
        return nxt[0]
        