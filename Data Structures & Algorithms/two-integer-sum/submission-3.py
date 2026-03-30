class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        f = {}
        for i in range(len(nums)):
            if target - nums[i] in f:
                return [f[target - nums[i]], i]
            f[nums[i]] = i
        return False