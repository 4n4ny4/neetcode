class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        def dfs(i, total, curr):
            if total == target:
                res.append(curr.copy())
                return
            if i == len(nums) or total > target:
                return
            curr.append(nums[i])
            dfs(i, total + nums[i], curr)
            curr.pop()
            j = i + 1
            while j < len(nums) and nums[j] == nums[i]:
                j += 1
            i = j
            dfs(i, total, curr)
        dfs(0, 0, [])
        return res  
            
