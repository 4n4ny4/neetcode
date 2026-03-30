class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        cache = {}
        def dfs(i, count, prev):
            if i == len(nums):
                return count
            opt1, opt2 = 0, 0
            if (i, count, prev) in cache:
                return cache[(i, count, prev)]
            # include
            if nums[i] > prev:
                opt1 = dfs(i + 1, count+1, nums[i])
            # don't include
            opt2 = dfs(i + 1, count, prev)
            cache[(i, count, prev)] = max(opt1, opt2)
            return cache[(i, count, prev)]
        return dfs(0, 0, -float('inf'))