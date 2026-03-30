class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        """
        bounded knapsack - 

        [1,5,10] amount = 12

        if empty array:
            dp[len(coins)] = 0


        """
        dp = {}
        def dfs(i, total, count): # total = sum up till now; count = num of coins
            if total < 0:
                return float('inf')
            if total == 0:
                return count
            if i == len(coins):
                return float('inf')
            if (total, count) in dp:
                return dp[(total, count)]
            res = min(
            dfs(i, total - coins[i], count +1), 
            dfs(i + 1, total, count))

            dp[(total, count)] = res
            return res

        res = dfs(0, amount, 0) 
        return res if res != float('inf') else -1