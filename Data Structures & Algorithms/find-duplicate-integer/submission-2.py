class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        for i in range(len(nums)):
            target_index = abs(nums[i]) - 1
            if nums[target_index] < 0:
                return target_index + 1
            nums[target_index] *= -1       
        return -1