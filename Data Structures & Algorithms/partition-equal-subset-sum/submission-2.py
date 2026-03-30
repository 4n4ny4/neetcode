class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        """
        """
        cache = {}
        def dfs(i, total1, total2):
            if i == len(nums):
                if total1 == total2:
                    return True
                return False
            if (i, total1, total2) in cache:
                return cache[(i, total1, total2)]
            res = dfs(i + 1, total1 + nums[i], total2) or dfs(i + 1, total1, total2 + nums[i])
            cache[(i, total1, total2)] = res
            return res
        return dfs(0, 0, 0)
        