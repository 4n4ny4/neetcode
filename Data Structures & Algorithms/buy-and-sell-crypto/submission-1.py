class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        """

        choose one day to buy and one day to sell in future
        buy low, sell high

        brute force:
        sell = 0
        buy = 0


        """
        maxProfit = 0
        for buy in range(len(prices)):
            for sell in range(buy + 1, len(prices)):
                profit = prices[sell] - prices[buy]
                profit = max(0, profit)
                maxProfit = max(maxProfit, profit)
        return maxProfit




