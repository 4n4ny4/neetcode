from typing import List

class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 1:
            return nums[0]
        if n == 2:
            return max(nums)

        def helper(arr: List[int]) -> int:
            rob1 = rob2 = 0
            for x in arr:
                rob1, rob2 = rob2, max(rob2, rob1 + x)
            return rob2

        # choose first (0), so we can't take 1 or n-1
        opt1 = nums[0] + helper(nums[2:-1])

        # choose last (n-1), so we can't take 0 or n-2
        opt2 = nums[-1] + helper(nums[1:-2])

        opt3 = helper(nums[1:-1])

        return max(opt1, opt2, opt3)