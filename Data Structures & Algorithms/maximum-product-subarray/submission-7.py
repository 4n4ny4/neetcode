class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        def maxSub(i):
            num = nums[i]
            maxNum = nums[i]
            for j in range(i + 1, len(nums)):
                num*= nums[j]
                maxNum = max(maxNum, num)
            return maxNum


        maxAmt = -float('inf')
        for i in range(len(nums)):
            maxAmt = max(maxAmt, maxSub(i))
        return maxAmt