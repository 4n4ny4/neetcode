class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        """
        two choices: maxProduct with that 
        """
        res = max(nums)
        curMax, curMin = 1, 1
        for n in nums:
            if n == 0:
                curMax, curMin = 1, 1
                continue
            tmp = n * curMax
            curMax = max(n * curMax, n, curMin * n)
            curMin = min(curMin * n, n, tmp)
            res = max(res, curMax, curMin)
        return res



        