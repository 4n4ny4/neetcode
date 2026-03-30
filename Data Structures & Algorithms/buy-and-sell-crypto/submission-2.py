class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        """

        choose one day to buy and one day to sell in future
        buy low, sell high

        brute force:
        sell = 0
        buy = 0


        """
        l, r = 0, 1
        maxProfit = 0
        while l < r and r < len(prices):
            if prices[r] > prices[l]:
                profit = prices[r] - prices[l]
                maxProfit = max(profit, maxProfit)
                r += 1
            else:
                l = r
                r = l + 1
        return maxProfit




