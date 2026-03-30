class Solution:
    def combinationSum4(self, nums: List[int], target: int) -> int:
        """
        dp[i] = num of combos that add up to i
        """
        dp = defaultdict(int)
        dp[0] = 1
        for i in range(target + 1):
            for num in nums:
                dp[i] += dp[i - num]
        print(dp)
        return dp[target]