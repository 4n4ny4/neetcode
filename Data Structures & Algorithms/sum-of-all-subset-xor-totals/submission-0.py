class Solution:
    def subsetXORSum(self, nums: List[int]) -> int:
        count = 0
        def findSubsets(i, curr):
            if i >= len(nums):
                nonlocal count
                res = 0
                for c in curr:
                    res = res ^ c
                count += res
                return
            curr.append(nums[i])
            findSubsets(i + 1, curr)
            curr.pop()
            findSubsets(i+1, curr)
        
        findSubsets(0, [])
        return count

        
        