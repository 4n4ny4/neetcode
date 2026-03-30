class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        def dfs(i, j):
            if j == len(nums):
                return 1
            opt1, opt2 = 0, 0
            if nums[j] > nums[i]:
                opt1 = 1 + dfs(j, j + 1)
            opt2 = dfs(i, j + 1) 
            return max(opt1, opt2)
        
        res = 0
        for j in range(len(nums)):
            res = max(res, dfs(j, j))
        return res
                
             