class Solution:
    def stoneGameII(self, piles: List[int]) -> int:
        """
        """
        dp = {}
        def dfs(i, aliceTurn, m):
            if i >= len(piles):
                return 0
            if (i, aliceTurn, m) in dp:
                return dp[(i, aliceTurn, m)]
            res = 0 if aliceTurn else float('inf')
            total = 0
            for n in range(1, m * 2 + 1):
                if aliceTurn:
                    if i + n - 1 >= len(piles):
                        break
                    total += piles[i + n - 1]
                    res = max(res, total + dfs(i + n, not aliceTurn, max(m, n)))
                else:
                    res = min(res, dfs(i + n, not aliceTurn, max(m, n)))
            dp[(i, aliceTurn, m)] = res
            return res
        return dfs(0, True, 1)
                    
                    





