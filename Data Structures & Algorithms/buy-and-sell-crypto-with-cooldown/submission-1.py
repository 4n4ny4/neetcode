class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        """
        - buy and sell one NeetCoin with cooldown of 1 day
        - max profit
        - two choices: buy or sell
        """
        dp = {}
        def dfs(i, bought):
            if i >= len(prices):
                return 0
            if (i, bought) in dp:
                return dp[(i, bought)]
            buy = -prices[i] + dfs(i+1, True)
            sell = 0
            if bought:
                sell = prices[i] + dfs(i + 2, False)
            doNothing = dfs(i + 1, bought)
            dp[(i, bought)] = max(buy, sell, doNothing)
            return dp[(i, bought)]
        
        return dfs(0, 0)