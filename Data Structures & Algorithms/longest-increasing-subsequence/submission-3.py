class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        cache = {}
        def dfs(i, prev):
            if i == len(nums):
                return 0
            opt1, opt2 = 0, 0
            if (i, prev) in cache:
                return cache[(i,prev)]
            # include
            if nums[i] > prev:
                opt1 = 1 + dfs(i + 1, nums[i])
            # don't include
            opt2 = dfs(i + 1, prev)
            cache[(i, prev)] = max(opt1, opt2)
            return cache[(i, prev)]
        return dfs(0, -float('inf'))