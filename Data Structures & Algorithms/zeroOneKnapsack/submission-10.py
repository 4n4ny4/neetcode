class Solution:
    def maximumProfit(self, profit: List[int], weight: List[int], capacity: int) -> int:
        # we gonna try thte recursive sol first O(2^n)
        STONES, CAP = len(profit), capacity + 1
        dp = [0] * CAP
        for c in range(CAP):
            if c - weight[0] >= 0:
                dp[c] = profit[0]
            else:
                dp[c] = 0
        
        for r in range(1, STONES):
            nxt = [0] * (CAP)
            for c in range(1, CAP):
                nxt[c] = dp[c]
                if c - weight[r] >= 0:
                    include = profit[r] + dp[c - weight[r]]
                    nxt[c] = max(include, nxt[c])
            dp = nxt
        return dp[CAP - 1]