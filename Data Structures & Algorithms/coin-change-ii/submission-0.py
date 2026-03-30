class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        """
        combinations - iterating over coins = outer for loop
        - dp going from 0 to amount
        dp[i] = max number of ways that total up to amount 
        - can reuse the same coin (unbounded knapsack -> forward direction)
        """
        dp = defaultdict(int)
        dp[0] = 1
        for coin in coins:
            for i in range(amount + 1):
                dp[i] += dp[i-coin]
        return dp[amount]

                
