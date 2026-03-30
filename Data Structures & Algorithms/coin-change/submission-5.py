class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        """
        dp[i] = number of coins to reach total of i
        """
        dp = [float('inf') for _ in range(amount + 1)]
        print(dp)
        dp[0] = 0

        for amt in range(1, amount + 1):
            for coin in coins:
                if amt - coin >= 0:
                    dp[amt] = min(dp[amt], 1 + dp[amt - coin])
        print(dp)
        return dp[amount] if dp[amount] != float('inf') else -1