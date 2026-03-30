class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        cache = defaultdict(bool)
        if sum(nums) % 2:
            return False
        target = sum(nums) // 2

        def dfs(i, total):
            if total > target:
                return False
            if total == target:
                return True
            if i >= len(nums):
                return False
            if (i,total) in cache:
                return cache[(i, total)]
            opt1 = dfs(i + 1, total + nums[i])
            opt2 = dfs(i + 1, total)
            cache[(i, total)] =  opt1 or opt2
            return cache[(i, total)]

        return dfs(0, 0)