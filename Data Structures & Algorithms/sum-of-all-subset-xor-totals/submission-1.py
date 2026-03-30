class Solution:
    def subsetXORSum(self, nums: List[int]) -> int:
        def dfs(i, total):
            if i >= len(nums):
                total += total
                return total
            sum1 = dfs(i+1, total ^ nums[i])
            sum2 = dfs(i + 1, total)
            return sum1 + sum2
        
        return dfs(0, 0) // 2

