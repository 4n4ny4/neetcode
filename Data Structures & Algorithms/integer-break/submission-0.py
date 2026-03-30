class Solution:
    def integerBreak(self, n: int) -> int:
        """
        - given an int n, break into sum of k positive ints where k >= 2
        - unbounded (forward); iterate through nums in outer loop
        - dp[i] = max product of positive ints that sum up to i
        - dp[0] = 0

        - dp[i] = max(dp[i - num] * num, dp[i])
        """
        dp = [-float('inf') for _ in range(n + 1)]
        dp[2] = 1
        for num in range(1, n + 1):
            for i in range(num, len(dp)):
                dp[i] = max(dp[i - num] * num, (i - num) * num, dp[i])
        return dp[n]


