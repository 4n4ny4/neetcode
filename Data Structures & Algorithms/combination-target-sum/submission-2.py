class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        subset = []
        def combinationSumHelper(i, total):
            if total == target:
                res.append(subset.copy())
                return
            if total > target or i >= len(nums):
                return
            subset.append(nums[i])
            combinationSumHelper(i, total + nums[i])

            subset.pop()
            combinationSumHelper(i+1, total)
        combinationSumHelper(0,0)
        return res
        

            