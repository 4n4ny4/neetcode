class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l, r = 0, 1
        maxProfit = 0
        while l < r and r < len(prices):
            if prices[r] > prices[l]:
                maxProfit = max(prices[r] - prices[l], maxProfit)
                r += 1
            else:
                l = r
                r += 1
        return maxProfit