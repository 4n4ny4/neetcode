
class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        sum = 0
        arr = []
        subset = []
        def combinationSumHelper(i, sum):
            if sum == target:
                arr.append(subset.copy())
                return arr
            if i == len(nums) or sum > target:
                return 
            subset.append(nums[i])
            combinationSumHelper(i, sum + nums[i])
            subset.pop()
            combinationSumHelper(i + 1, sum)
        combinationSumHelper(0,0)
        return arr
