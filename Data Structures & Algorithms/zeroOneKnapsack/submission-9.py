class Solution:
    def maximumProfit(self, profit: List[int], weight: List[int], capacity: int) -> int:
        # we gonna try thte recursive sol first O(2^n)
        STONES, CAP = len(profit), capacity + 1
        dp = {}
        for r in range(STONES):
            dp[(r, 0)] = 0
        for c in range(CAP):
            if c - weight[0] >= 0:
                dp[(0,c)] = profit[0]
            else:
                dp[(0, c)] = 0
        
        for r in range(1, STONES):
            for c in range(1, CAP):
                exclude = dp[(r - 1, c)]
                include = 0
                if c - weight[r] >= 0:
                    include = profit[r] + dp[(r - 1, c - weight[r])]
                dp[(r,c)] = max(exclude, include)
        return dp[(STONES - 1, CAP - 1)]