class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        run = 0
        res = nums[0]
        for n in nums:
            if run < 0:
                run = 0
            run += n
            res = max(res, run)
            
        return res

