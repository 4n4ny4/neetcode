class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        """
        two things we need to keep track of:
        - index and the total sum
        - when the index = last index, we check if sum is == target and if so return 1 else 0
        - if we've laready encountered the same target at the same level/index we just return the cached sol
        - else we either add the positive number to total or subtract number from total
        and return the sum
        - return teh backtracked sol
        """
        dp = {}
        def backtrack(index, total):
            if index == len(nums):
                if total == target:
                    return 1
                else:
                    return 0
            if (index, total) in dp:
                return dp[(index, total)]
            
            dp[(index, total)] = backtrack(index + 1, total + nums[index]) + backtrack(index + 1, total - nums[index])
            # gives number of ways to reach total sum = target starting from i
            return dp[(index, total)]
        return backtrack(0, 0)
    
        