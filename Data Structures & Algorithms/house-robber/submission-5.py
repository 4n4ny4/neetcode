class Solution:
    def rob(self, nums: List[int]) -> int:
        dp = defaultdict(int)
        for i in range(len(nums) - 1, -1, -1):
            opt1 = nums[i] + dp[i+2]
            opt2 = dp[i+1]
            dp[i] = max(opt1, opt2)
        return dp[0]

