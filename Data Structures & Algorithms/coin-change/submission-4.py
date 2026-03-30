class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        """
        - return min number of coins to make exact target amount
        - dp[i] = min amount of coins to sum up to i
        - recurrence relation:
        for coin in coins:
            dp[i] = min(dp[i], 1 + dp[i- coin])
        """
        dp = [float('inf') for _ in range(amount + 1)]
        dp[0] = 0
        for i in range(1, amount+1):
            for coin in coins:
                if 0 <= i - coin < len(dp):
                    dp[i] = min(dp[i], 1 + dp[i-coin])
        res = dp[amount]
        return res if res != float('inf') else -1

















        # cache = {}
        # def dfs(i, total, count):
        #     if (i, total, count) in cache:
        #         return cache[(i, total, count)]
        #     if i == len(coins):
        #         return float('inf')
        #     if total > amount:
        #         return float('inf')
        #     if total == amount:
        #         return count
        #     cnt = min(dfs(i, total + coins[i], count + 1), dfs(i + 1, total, count))
        #     cache[(i, total, count)] = cnt
        #     return cnt
        # res = dfs(0,0,0) 
        # return res if res != float('inf') else -1

