class Solution:
    def canJump(self, nums: List[int]) -> bool:
        """
        """
        cache = {}
        def helper(i):
            if i >= len(nums):
                return False
            if i == len(nums) - 1:
                return True
            if i in cache:
                return cache[i]
            res = False
            for step in range(1,nums[i]+1):
                res = helper(step + i) or res
            cache[i] = res
            return cache[i]
        return helper(0)


