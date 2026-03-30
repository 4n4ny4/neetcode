class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        comb = []
        combs = []
        def dfs(i, comb, combs):
            print(comb)
            if sum(comb) == target:
                combs.append(comb.copy())
            if i >= len(nums) or sum(comb) >= target:
                return
            # include again
            comb.append(nums[i])
            dfs(i, comb, combs)
            comb.pop()
            # skip
            dfs(i + 1, comb, combs)
            
                
           
            

            
            
        dfs(0, comb, combs)
        return combs
        

            