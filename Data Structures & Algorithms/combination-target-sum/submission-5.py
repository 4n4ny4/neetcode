class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        subset = []
        subsets = []
        total = 0
        def dfs(i, total):
            print(subset)
            if total == target:
                subsets.append(subset.copy())
                return
            if total > target or i >= len(nums):
                return
            # append num to subset
            subset.append(nums[i])
            dfs(i, total + nums[i])
            subset.pop()
            # skip num
            dfs(i + 1, total)
        dfs(0, 0)
        return subsets
