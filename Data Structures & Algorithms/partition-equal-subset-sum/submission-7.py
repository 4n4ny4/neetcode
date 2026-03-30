class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if sum(nums) % 2:
            return False
        
        t = sum(nums) // 2
        dp = {}

        def dfs(i, target):
            if i == len(nums):
                return False
            if target == t:
                return True
            if (i, target) in dp:
                return dp[(i, target)]
            res = dfs(i+1, target) or dfs(i+1, target + nums[i])
            return res
        return dfs(0, 0)
            
