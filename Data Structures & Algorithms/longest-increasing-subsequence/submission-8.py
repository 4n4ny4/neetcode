class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        dp = defaultdict(int)
        dp[len(nums) - 1] = 1
        for i in range(len(nums) - 1, -1, -1):
            res = 1
            for j in range(i + 1, len(nums)):
                if nums[j] > nums[i]:
                    res = max(res, 1 + dp[j])
                dp[i] = res
        return max(dp.values())


                
             