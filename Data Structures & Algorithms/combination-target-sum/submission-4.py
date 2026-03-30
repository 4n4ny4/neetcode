class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        comb = []
        combs = []
        def dfs(i, comb, combs, total):
            print(comb)
            if total == target:
                combs.append(comb.copy())
            if i >= len(nums) or sum(comb) >= target:
                return
            # include again
            comb.append(nums[i])
            total += nums[i]
            dfs(i, comb, combs, total)
            comb.pop()
            total -= nums[i]
            # skip
            dfs(i + 1, comb, combs, total)
            
                
           
            

            
            
        dfs(0, comb, combs, 0)
        return combs
        

            