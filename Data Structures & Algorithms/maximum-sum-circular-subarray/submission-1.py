class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        """
        - circular; return max sum of nonempty subarray
        - two versions: 
            - one where you must include first elem and last elem
            - normal
        take max of both

        """
        def findMax(s, e):
            res = 0
            maxRes = nums[s]
            for i in range(s, e+1):
                if res < 0:
                    res = 0
                res += nums[i]
                maxRes = max(res, maxRes)
            return maxRes

        def findMin(s, e):
            res = 0
            minRes = nums[s]
            for i in range(s, e+1):
                if res > 0:
                    res = 0
                res += nums[i]
                minRes = min(res, minRes)
            return minRes
        if all(digit < 0 for digit in nums):
            return max(nums)
        opt1 = findMax(0, len(nums) - 1)
        opt2 = sum(nums) - findMin(0, len(nums) - 1)
        return max(opt1, opt2)

                