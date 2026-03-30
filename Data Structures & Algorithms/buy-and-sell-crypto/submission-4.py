class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        """
        sliding window: every time our profit is -'ve we collapse the window
        """
        if len(prices) <= 1:
            return 0
        l, r = 0, 1
        maxProfit = 0
        while r < len(prices):
            if prices[r] - prices[l] > 0:
                maxProfit = max(maxProfit, prices[r] - prices[l])
                r += 1
            else:
                l = r
                r += 1
        return maxProfit