class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        """
        - buy and sell one NeetCoin with cooldown of 1 day
        - max profit
        - two choices: buy or sell
        dp[i] = max profit on the ith day if we choose to buy, sell or do nothing
        """
        dp1Buy, dp1Sell, dp2Buy = 0, 0, 0
        for i in range(len(prices) - 1, -1, -1):
            dpBuy = max(dp1Buy, dp1Sell - prices[i])
            dpSell = max(dp1Sell, dp2Buy + prices[i])
            dp2Buy = dp1Buy
            dp1Buy, dp1Sell = dpBuy, dpSell
        
        return dp1Buy
                
                
                
