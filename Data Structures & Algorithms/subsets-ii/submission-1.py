class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        subsets = []
        subset = []
        nums.sort()
        def dfs(i):
            print("subset", subset)
            if i > len(nums) - 1:
                subsets.append(subset.copy())
                return 
            
            subset.append(nums[i])
            dfs(i+1)
            subset.pop()
            curr = i
            while curr + 1 < len(nums) and nums[curr] == nums[curr+1]:
                curr += 1
            dfs(curr + 1)

        dfs(0)
        return subsets
            