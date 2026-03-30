# finding subsets using backtracking
class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        subset = []
        res = []
        i = 0
        def dfs(i, subset, res):
            if i >= len(nums):
                res.append(subset.copy())
                return
            # include
            subset.append(nums[i])
            dfs(i+1, subset, res)
            subset.pop()
            # skip
            dfs(i+1, subset, res)
        dfs(0, subset, res)
        return res
            
                