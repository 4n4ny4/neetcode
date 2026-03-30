class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        """
        """
        L, R = 0, 1
        maxProfit = 0
        while L <= R and R < len(prices):
            maxProfit = max(maxProfit, prices[R] - prices[L])
            if prices[R] - prices[L] < 0:
                L = R
            R += 1
        return maxProfit
            


