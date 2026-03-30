class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        maxSum = nums[0]
        curSum = 0
        i = 0
        while i < len(nums):
            curSum += nums[i]
            if curSum < 0:
                curSum = 0
            maxSum = max(curSum, maxSum)
            i += 1
        return maxSum if maxSum != 0 else max(nums)
