class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        subset = []
        res = []
        i = 0
        nums.sort()
        def dfs(subset, res, i):
            if i >= len(nums):
                res.append(subset.copy())
                return
            # include
            subset.append(nums[i])
            dfs(subset, res, i+1)
            subset.pop()

            #remove
            while i + 1 < len(nums) and nums[i] == nums[i+1]:
                i += 1
            dfs(subset, res, i+1)

        dfs(subset, res, 0)
        return res