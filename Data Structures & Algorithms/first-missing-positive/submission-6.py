class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        fillerval = len(nums) + 1
        for i in range(len(nums)):
            if nums[i] <= 0:
                nums[i] = fillerval
        
        for i in range(len(nums)):
            index = abs(nums[i]) - 1
            if index < len(nums):
                nums[index] = -nums[index] if nums[index] > 0 else nums[index]
        print(nums)
        for i in range(1, len(nums) + 1):
            if nums[i - 1] > 0:
                return i 
        return len(nums) + 1

