class Solution:
    # 2 10 10 10 30 
    def removeDuplicates(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return 1
        i, j = 0, 1
        while j < len(nums):
            while j < len(nums) and nums[j] == nums[j-1]:
                j += 1
            if j >= len(nums):
                break
            i += 1
            nums[i] = nums[j]
            j += 1
        return i + 1